# Autonomous Insurance Claims Processing Agent

## Project Overview

This project implements an AI-powered Insurance Claims Processing Agent that automatically extracts structured information from FNOL (First Notice of Loss) PDF documents and applies business routing rules to determine the appropriate processing workflow.

The system uses Large Language Models (LLMs), LangChain, and Streamlit to automate insurance claim intake and decision-making.

This simulates a real-world insurance automation system used by insurance companies to process incoming claims efficiently.

---

## Problem Statement

Insurance companies receive FNOL forms in PDF format containing important claim information such as:

- Policy Number
- Policyholder Name
- Incident Date and Time
- Location of Incident
- Description of Incident
- Asset Information
- Estimated Damage
- Claim Type

Manual processing of these forms is:

- Time-consuming
- Error-prone
- Not scalable

This project automates the process using AI.

---

## Solution Overview

This system performs the following tasks:

1. User uploads FNOL PDF document
2. System extracts text from PDF using pdfplumber
3. Extracted text is sent to AI model using LangChain
4. AI extracts structured fields
5. Routing logic is applied
6. Result is displayed to user

---

## Features

- Upload FNOL PDF through web interface
- Automatic information extraction using AI
- Supports ACORD FNOL forms
- Applies business routing rules automatically
- Displays structured JSON output
- Easy-to-use interface
- Ready for deployment

---

## Technologies Used

### Programming Language
- Python

### Libraries
- LangChain
- langchain-openai
- pdfplumber
- Streamlit
- python-dotenv
- openai

### AI Model
- Llama 3.1 8B Instruct (via OpenRouter)

### Interface
- Streamlit Web Application

---

## Project Architecture

User uploads PDF
↓
Streamlit Web Interface
↓
ClaimsProcessingAgent
↓
pdfplumber extracts text
↓
LangChain sends text to AI Model
↓
AI extracts structured data
↓
Routing rules applied
↓
Result displayed to user

---

## Extracted Fields

The system extracts the following fields:

### Policy Information
- policyNumber
- policyholderName
- effectiveDates

### Incident Information
- incidentDate
- incidentTime
- location
- incidentDescription

### Involved Parties
- claimant
- thirdParties
- contactDetails

### Asset Information
- assetType
- assetId
- estimatedDamage

### Claim Information
- claimType
- attachments
- initialEstimate

---

## Routing Rules Implemented

The system applies the following business rules:

### Rule 1: Fast-track
If estimatedDamage < 25000  
→ recommendedRoute = Fast-track

### Rule 2: Manual Review
If mandatory fields missing  
→ recommendedRoute = Manual Review

Mandatory fields:
- policyNumber
- estimatedDamage
- claimType

### Rule 3: Investigation Flag
If incidentDescription contains keywords:
- fraud
- staged
- inconsistent

→ recommendedRoute = Investigation Flag

### Rule 4: Specialist Queue
If claimType = injury  
→ recommendedRoute = Specialist Queue

---

## Project Structure

claims-agent/
│
├── claims_agent.py # Core AI agent logic
├── app.py # Streamlit upload interface
├── requirements.txt # Dependencies
├── README.md # Documentation
├── .env # API key configuration
├── input/ # Input PDFs (optional)
├── output/ # Output results (optional)

---

## How the System Works

### Step 1: Upload PDF
User uploads FNOL PDF via Streamlit interface.

### Step 2: Text Extraction
pdfplumber extracts text from PDF.

### Step 3: AI Processing
LangChain sends text to AI model.

AI extracts structured fields.

### Step 4: Routing Decision
Python logic applies routing rules.

### Step 5: Output Display
Result is displayed in browser.

---

## Installation Guide

### Step 1: Clone Repository

git clone https://github.com/YOUR_USERNAME/claims-agent.git

cd claims-agent

---

### Step 2: Create Virtual Environment

Windows:
python -m venv venv
venv\Scripts\activate


Mac/Linux:
python3 -m venv venv
source venv/bin/activate


---

### Step 3: Install Dependencies
pip install -r requirements.txt

---

### Step 4: Configure API Key

Create file named `.env`

Add:
OPENAI_API_KEY=your_openrouter_api_key
OPENAI_BASE_URL=https://openrouter.ai/api/v1

---

## Running the Application

Run Streamlit app:
streamlit run app.py

Browser will open automatically:
http://localhost:8501


Upload PDF to see results.

---

## Example Output
{
"extractedFields": {
"policyNumber": "ABC123456",
"policyholderName": "John Smith",
"estimatedDamage": "18000",
"claimType": "Vehicle"
},
"missingFields": [],
"recommendedRoute": "Fast-track",
"reasoning": "Damage less than 25000"
}


---

## Approach and Methodology

This project was developed using the following approach:

1. Understanding FNOL form structure
2. Using pdfplumber for PDF text extraction
3. Using LangChain for AI integration
4. Designing structured prompt for extraction
5. Implementing routing logic
6. Building web interface using Streamlit
7. Testing with sample FNOL PDFs
8. Preparing deployment-ready system

---

## Advantages

- Automates manual claim processing
- Reduces processing time
- Improves efficiency
- Accurate data extraction
- Scalable solution
- Easy-to-use interface

---

## Future Improvements

- Support scanned PDFs using OCR
- Add database integration
- Improve fraud detection
- Add multi-file upload
- Add user authentication

---

## Deployment

This application can be deployed using:

- Streamlit Cloud
- Local machine
- Cloud platforms

Deployment steps:

1. Upload project to GitHub
2. Connect GitHub to Streamlit Cloud
3. Add API key in secrets
4. Deploy application

---

## Author

Developed as part of AI Insurance Claims Processing project.

Demonstrates:

- AI Agent Development
- Document Processing
- LangChain Integration
- AI-based Automation
- Web Interface Deployment

