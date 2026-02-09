import streamlit as st
from claims_agent import ClaimsProcessingAgent
import os

st.title("Insurance Claims Processing Agent")

uploaded_file = st.file_uploader("Upload FNOL PDF", type=["pdf"])

if uploaded_file:

    os.makedirs("temp", exist_ok=True)

    file_path = f"temp/{uploaded_file.name}"

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    agent = ClaimsProcessingAgent()

    text = agent.extract_text(file_path)

    chain = agent.prompt | agent.llm

    response = chain.invoke({"text": text})

    fields = agent.extract_json(response.content)

    route, missing, reason = agent.route_claim(fields)

    result = {
        "extractedFields": fields,
        "missingFields": missing,
        "recommendedRoute": route,
        "reasoning": reason
    }

    st.json(result)
