import base64
import PyPDF2
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import os

# Define the Main scope
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']
custom_directory = os.path.join(os.path.expanduser("~"), "Downloads")


def authenticate_gmail_api():
    creds = None
    # Load saved tokens if available
    if os.path.exists('token.json'):

        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    # If no tokens exist or they are invalid, start the OAuth flow
    if not creds or not creds.valid:

        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)

            creds = flow.run_local_server(port=0)

        # Save the credentials
        with open('token.json', 'w') as token_file:
            token_file.write(creds.to_json())

    return creds


def save_mail_attachment(sender_email, subject):

    creds = authenticate_gmail_api()

    service = build('gmail', 'v1', credentials=creds)

    query = f'from:{sender_email} subject:"{subject}"'

    results = service.users().messages().list(userId='me', q=query, maxResults=1).execute()
    messages = results.get('messages', [])
    # print(messages)

    if not messages:
        return "No emails found."
    else:
        msg_id = messages[0]['id']
        mail = service.users().messages().get(userId='me', id=msg_id, format='full').execute()

        payload = mail['payload']

        parts = payload['parts'][1]

        body = parts['body']

        attachment_id = body['attachmentId']
        attachment_data = service.users().messages().attachments().get(userId='me', messageId=msg_id, id=attachment_id).execute()

        # Decode file
        file_data = base64.urlsafe_b64decode(attachment_data['data'])
        file_name = parts['filename']
        # print(filename)

        # Specify the custom directory path
        os.makedirs(custom_directory, exist_ok=True)
        file_path = os.path.join(custom_directory, file_name)

        with open(file_path, 'wb') as f:
            f.write(file_data)
        print(f"Attachment '{file_name}' saved.")
        return file_path, file_name


def decrypt_pdf(input_path, output_path, password):
    # Open the encrypted file for reading
    with open(input_path, "rb") as encrypted_file:
        reader = PyPDF2.PdfReader(encrypted_file)

        if reader.is_encrypted:
            reader.decrypt(password)

        # Save the decrypted content to a new file
        with open(output_path, "wb") as decrypted_file:
            writer = PyPDF2.PdfWriter()
            for page in reader.pages:
                writer.add_page(page)
            writer.write(decrypted_file)

    os.remove(input_path)  # Delete the original encrypted file
    os.rename(output_path, input_path)  # Replace with the decrypted file


def save_pdf_file(sender_email, subject, password):

    file_path, file_name = save_mail_attachment(sender_email, subject)
    # print(file_path)
    # print(file_name)

    # Decrypt file
    temp_file_path = os.path.join(custom_directory, "temp.pdf")

    decrypt_pdf(file_path, temp_file_path, password)

    return file_path, file_name



save_pdf_file("SENDER_MAIL_ID", "SUBJECT", "PASSWORD")
