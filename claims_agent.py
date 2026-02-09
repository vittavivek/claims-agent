import pdfplumber
import os
import json
import re
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

class ClaimsProcessingAgent:

    def __init__(self):

        self.llm = ChatOpenAI(
            model="meta-llama/llama-3.1-8b-instruct",
            temperature=0,
            api_key=os.getenv("OPENAI_API_KEY"),
            base_url=os.getenv("OPENAI_BASE_URL")
        )

        self.prompt = ChatPromptTemplate.from_template("""
Extract ALL FNOL insurance claim fields.

Return STRICT JSON:

{{
"policyNumber": "",
"policyholderName": "",
"effectiveDates": "",

"incidentDate": "",
"incidentTime": "",
"location": "",
"incidentDescription": "",

"claimant": "",
"thirdParties": "",
"contactDetails": "",

"assetType": "",
"assetId": "",
"estimatedDamage": "",

"claimType": "",
"attachments": "",
"initialEstimate": ""
}}

Document:
{text}
""")


    def extract_text(self, file_path):

        text = ""

        try:

            with pdfplumber.open(file_path) as pdf:

                for page in pdf.pages:

                    page_text = page.extract_text()

                    if page_text:
                        text += page_text + "\n"

        except Exception as e:

            print("Error:", e)

        return text


    def extract_json(self, text):

        start = text.find("{")
        end = text.rfind("}") + 1

        if start != -1 and end != -1:

            try:
                return json.loads(text[start:end])
            except:
                return {}

        return {}


    def route_claim(self, fields):

        mandatory = ["policyNumber", "estimatedDamage", "claimType"]

        missing = []

        for field in mandatory:

            if not fields.get(field):
                missing.append(field)

        description = fields.get("incidentDescription", "").lower()

        claim_type = fields.get("claimType", "").lower()

        damage = fields.get("estimatedDamage", "")

        if missing:
            return "Manual Review", missing, "Mandatory fields missing"

        fraud_words = ["fraud", "staged", "inconsistent"]

        for word in fraud_words:

            if word in description:
                return "Investigation Flag", [], "Fraud keyword detected"

        if "injury" in claim_type:
            return "Specialist Queue", [], "Injury claim"

        try:
            damage_value = float(re.sub("[^0-9.]", "", str(damage)))

            if damage_value < 25000:
                return "Fast-track", [], "Damage less than 25000"

        except:
            pass

        return "Manual Review", [], "Default routing"
