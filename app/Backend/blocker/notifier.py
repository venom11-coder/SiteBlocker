import os
from twilio.rest import Client
from dotenv import load_dotenv


load_dotenv()

def send_sms(message: str) -> None:

    try:
    
     sid = os.getenv("TWILIO_ID")
     tok = os.getenv("TWILIO_AUTH_TOKEN")
     from_n = os.getenv("TWILIO_FROM_NUMBER")
     to_n = os.getenv("TWILIO_TO_NUMBER")

     print(f"TWILIO_ACCOUNT_SID: {sid}")
     print(f"TWILIO_AUTH_TOKEN: {tok}")
     print(f"TWILIO_FROM_NUMBER: {from_n}")
     print(f"TWILIO_TO_NUMBER: {to_n}")


     if not all([sid, tok, from_n, to_n]):
         return
    


     client = Client(sid, tok)
     client.messages.create(body=message, from_=from_n, to=to_n)

     print("SMS sent successfully.")
    except Exception as e:
        print(f"Failed to send SMS: {e}")


def send_whatsapp(message: str) -> None:
    try:
        sid = os.getenv("TWILIO_ID")
        tok = os.getenv("TWILIO_AUTH_TOKEN")
        from_n = os.getenv("TWILIO_W_FROM_NUMBER")
        to_n = os.getenv("TWILIO_TO_NUMBER")
    
        print(f"TWILIO_ACCOUNT_SID: {sid}")
        print(f"TWILIO_AUTH_TOKEN: {tok}")
        print(f"TWILIO_FROM_NUMBER: {from_n}")
        print(f"TWILIO_TO_NUMBER: {to_n}")
    
        if not all([sid, tok, from_n, to_n]):
            return
    
        client = Client(sid, tok)
        client.messages.create(body=message, from_=f"whatsapp:{from_n}", to=f"whatsapp:{to_n}")
    
        print("WhatsApp message sent successfully.")
    except Exception as e:
        print(f"Failed to send WhatsApp message: {e}")


#send_sms("yo")