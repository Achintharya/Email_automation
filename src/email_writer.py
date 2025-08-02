import os
import json
import sys
from datetime import datetime
from openai import AzureOpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

def save_email_to_file(response, company_name):
    # Create emails directory if it doesn't exist
    if not os.path.exists("emails"):
        os.makedirs("emails")
    
    # Format the date for the filename
    current_date = datetime.now().strftime("%Y%m%d")
    file_name = f"emails/{company_name.replace(' ', '_')}_{current_date}.txt"
    
    with open(file_name, 'w', encoding='utf-8') as file:
        file.write(response)
    print(f"The email has been saved to '{file_name}'.")
    return file_name

# Function to generate an email using Azure OpenAI
def generate_email(client, email_style, company_name, company_email, company_description):
    current_date = datetime.now().strftime("%Y-%m-%d")
    current_time = datetime.now().strftime("%H:%M:%S")
    
    prompt_message = f"Current Date and Time: {current_date}, {current_time}\n" \
                     f"Email Style Guide: {email_style}\n" \
                     f"Company Name: {company_name}\n" \
                     f"Company Email: {company_email}\n" \
                     f"Company Description: {company_description}\n" \
                     f"Task: Generate a professional email to {company_name} at {company_email} " \
                     f"following the email style guide to invite them to collaborate with NexaThread."\
                     f"Never use bold text."

    try:
        # Generate email using Azure OpenAI
        response = client.chat.completions.create(
            model="gpt-4o-mini",  # Use the model deployed on your Azure account
            messages=[
                {"role": "system", "content": "### You are an AI that writes professional emails following the provided style guide. Generate an email to a company about a potential collaboration with NexaThread. ###"},
                {"role": "user", "content": prompt_message}
            ],
            temperature=0.7,
            max_tokens=800
        )

        # Extract just the email content
        email_content = response.choices[0].message.content
        
        # Format the email with proper headers
        formatted_email = f"To: {company_email}\n" \
                         f"From: contact@nexathread.com\n" \
                         f"Subject: Collaboration Opportunity with NexaThread for {company_name}\n\n" \
                         f"{email_content}"
        
        return formatted_email

    except Exception as error:
        print(f"Error generating email: {error}")
        return f"Error: Could not generate email for {company_name}."

def start():
    try:
        # Check for required environment variables
        api_key = os.getenv("AZURE_OPENAI_API_KEY")
        endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        
        if not api_key or not endpoint:
            print("Error: Azure OpenAI API key or endpoint not found in environment variables.")
            print("Please set AZURE_OPENAI_API_KEY and AZURE_OPENAI_ENDPOINT in your .env file.")
            return
        
        # Initialize Azure OpenAI client
        client = AzureOpenAI(
            api_key=api_key,
            api_version="2023-05-15",  # Update this to the appropriate API version
            azure_endpoint=endpoint
        )
        
        # Read email style
        with open("./data/email_style.txt", "r", encoding='utf-8') as file:
            email_style = file.read()

        # Read company list
        with open("./data/company_list.json", "r", encoding='utf-8') as file:
            companies = json.load(file)

        # Check if specific companies were specified in command line arguments
        target_companies = sys.argv[1:] if len(sys.argv) > 1 else None
        
        emails_generated = 0
        
        # Generate emails for each company
        for company in companies:
            company_name = company["name"]
            company_email = company["email"]
            company_description = company["description"]
            
            # If target companies specified, only generate for those
            if target_companies and company_name not in target_companies:
                continue
                
            print(f"Generating email for {company_name}...")
            email_content = generate_email(client, email_style, company_name, company_email, company_description)
            file_name = save_email_to_file(email_content, company_name)
            print(f"Email for {company_name} saved to {file_name}")
            emails_generated += 1
            
        print(f"Email generation complete. Generated {emails_generated} emails.")

    except Exception as error:
        print(f"An error occurred: {error}")

# Start the process
if __name__ == "__main__":
    start()
