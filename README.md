# LinkedIn Cold Emailer

This project is a LinkedIn cold emailer designed using Apollo and Selenium WebDriver. It allows users to search for top profiles with specific designations and companies, extract and save emails, and send customized personal emails. Additionally, it has features to save contacts and send connection requests on LinkedIn.

## Features

- **Profile Search**: Search for top n profiles based on specific designations and companies.
- **Email Extraction**: Extract and save emails from the searched profiles.
- **Customized Emails**: Send personalized emails to the extracted contacts.
- **Save Contacts**: Save the contacts for future use.
- **Connection Requests**: Send connection requests on LinkedIn.

## Setup Instructions

Follow these steps to set up and use the LinkedIn Cold Emailer:

1. **Apollo Account**: 
   - Create an Apollo account and add the Apollo extension to your browser.

2. **Configure Credentials**:
   - Open `credentials.py` and enter your email and Apollo credentials.

3. **Customize Message**:
   - Open `message.py` and update it with the message you want to send.

4. **Update Search Parameters**:
   - Specify the designation and companies you are searching for in `persons` and their websites (e.g., oracle.com, google.com).

5. **Select Pages to Iterate**:
   - Choose the number of pages you want to iterate through for the search results.

6. **Run the Emailer**:
   - Execute `mail_referral.py` to search for profiles on LinkedIn, extract emails, and send customized emails.

7. **Send Connection Requests**:
   - Run `linkedinconnection.py` to send connection requests on LinkedIn.

## Usage

1. **Ensure all dependencies are installed**:
   - Use the requirements.txt to install all necessary libraries.

   ```sh
   pip install -r requirements.txt
