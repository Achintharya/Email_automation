# NexaThread Outreach Automation

This project automates the process of generating personalized outreach emails to potential business partners using Azure OpenAI.

## Overview

The NexaThread Outreach Automation tool reads company information from a JSON file and generates tailored emails based on a predefined email style guide. The emails are personalized to each company's specific focus and saved as text files for review before sending.

## Features

- Reads company data from a structured JSON file
- Uses a customizable email style guide to maintain consistent messaging
- Generates personalized emails using Azure OpenAI
- Saves emails to individual files with company name and date
- Supports targeting specific companies via command-line arguments

## Project Structure

```
NexaThread/Outreach_automation/
├── .env                  # Environment variables for Azure OpenAI
├── data/
│   ├── company_list.json # List of companies with contact information
│   └── email_style.txt   # Email style guide
├── emails/               # Generated emails are saved here
└── src/
    └── email_writer.py   # Main script for email generation
```

## Setup

1. Clone this repository
2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```
3. Set up your Azure OpenAI credentials in the `.env` file:
   ```
   AZURE_OPENAI_API_KEY=your_api_key
   AZURE_OPENAI_ENDPOINT=your_endpoint
   ```

## Usage

### Generate emails for all companies

```
python src/email_writer.py
```

### Generate emails for specific companies

```
python src/email_writer.py "Company Name 1" "Company Name 2"
```

## Company Data Format

Add companies to `data/company_list.json` using the following format:

```json
[
  {
    "name": "Company Name",
    "email": "contact@company.com",
    "description": "Brief description of the company and its focus."
  }
]
```

## Email Style Customization

Modify the `data/email_style.txt` file to change the style and tone of the generated emails.

## Output

Generated emails are saved in the `emails/` directory with filenames in the format:
`Company_Name_YYYYMMDD.txt`
