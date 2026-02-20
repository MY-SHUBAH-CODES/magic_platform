from twilio.rest import Client
from django.conf import settings

client = Client(settings.TWILIO_ACCOUNT_SID, settings.TWILIO_AUTH_TOKEN)

def send_whatsapp(to_number: str, message: str):
    """
    Send WhatsApp message via Twilio.
    to_number: must start with 'whatsapp:+countrycode'
    """
    if not to_number.startswith("whatsapp:"):
        to_number = f"whatsapp:{to_number}"
    
    return client.messages.create(
        from_=settings.TWILIO_WHATSAPP_NUMBER,
        body=message,
        to=to_number
    )

