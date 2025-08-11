Overview
This project automates the process of accessing Gmail, reading emails, and downloading attachments using the Gmail API and Python.
It is designed to save time by eliminating the need to manually search and download email attachments.

🚀 Features
Connects to Gmail using Gmail API (OAuth 2.0 authentication).

Reads unread or specific filter-based emails.

Downloads attachments automatically to a local folder.

Supports multiple attachment formats.

Handles token refresh and authentication seamlessly.

🛠️ Tech Stack
Python 3.x

Gmail API

Google API Client Library

OAuth 2.0

⚙️ Setup & Installation
Enable Gmail API

Go to Google Cloud Console

Create a new project and enable Gmail API

Download the credentials.json file and place it in the project root.

Install Dependencies

pip install -r requirements.txt

Run the Script

python save_attachment.py
On the first run, a browser window will open for Google account authentication.
The token.json file will be created for future runs.

📝 Usage
Modify the script to set filters (e.g., sender email, subject, date range).

All attachments will be saved in the Downloads folder.

