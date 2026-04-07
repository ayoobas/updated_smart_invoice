import os
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

def send_whatsapp_message(to_number, body_text, media_url=None):
    client = Client(os.getenv('TWILIO_ACCOUNT_SID'), os.getenv('TWILIO_AUTH_TOKEN'))
    
    # Ensure numbers are in E.164 format (e.g., +23480...)
    from_whatsapp_number = os.getenv('TWILIO_WHATSAPP_NUMBER')
    to_whatsapp_number = f'whatsapp:{to_number}'
    
    message_params = {
        'from_': from_whatsapp_number,
        'body': body_text,
        'to': to_whatsapp_number
    }
    
    if media_url:
        message_params['media_url'] = [media_url]

    message = client.messages.create(**message_params)
    return message.sid