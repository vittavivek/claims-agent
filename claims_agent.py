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

Extract actual filled values only. Ignore template labels like "POLICY NUMBER", "ESTIMATE AMOUNT", etc.

Document:
{text}
""")


    # Extract text from PDF
    def extract_text(self, file_path):

        text = ""

        try:

            with pdfplumber.open(file_path) as pdf:

                for page in pdf.pages:

                    page_text = page.extract_text()

                    if page_text:
                        text += page_text + "\n"

        except Exception as e:

            print("Error reading PDF:", e)

        return text


    # Safely extract JSON from LLM response
    def extract_json(self, text):

        start = text.find("{")
        end = text.rfind("}") + 1

        if start != -1 and end != -1:

            try:
                return json.loads(text[start:end])
            except:
                return {}

        return {}


    # Check if value is template label (not real data)
    def is_template_value(self, value):

        if not value:
            return True

        value = value.lower().strip()

        template_keywords = [
            "policy number",
            "estimate amount",
            "name of insured",
            "date of loss",
            "location of loss",
            "description of accident",
            "contact insured",
            "veh #",
            "year make",
            "plate number",
            "state"
        ]

        for keyword in template_keywords:

            if keyword in value:
                return True

        return False


    # Routing logic with template detection
    def route_claim(self, fields):

        mandatory = ["policyNumber", "estimatedDamage", "claimType"]

        missing = []

        # Detect missing or template values
        for field in mandatory:

            value = fields.get(field, "")

            if not value or self.is_template_value(value):
                missing.append(field)

        description = fields.get("incidentDescription", "").lower()

        claim_type = fields.get("claimType", "").lower()

        damage = fields.get("estimatedDamage", "")

        # Rule 1: Missing mandatory fields
        if missing:
            return "Manual Review", missing, "Mandatory fields missing or template values"

        # Rule 2: Fraud detection
        fraud_words = ["fraud", "staged", "inconsistent"]

        for word in fraud_words:

            if word in description:
                return "Investigation Flag", [], "Fraud keyword detected"

        # Rule 3: Injury claim
        if "injury" in claim_type:
            return "Specialist Queue", [], "Injury claim"

        # Rule 4: Fast-track
        try:

            damage_value = float(re.sub("[^0-9.]", "", str(damage)))

            if damage_value < 25000:
                return "Fast-track", [], "Damage less than 25000"

        except:
            pass

        return "Manual Review", [], "Default routing"
