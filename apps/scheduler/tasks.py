from celery import shared_task
from django.core.mail import send_mail
from django.utils import timezone
from .models import ScheduledEmail
from django.conf import settings
from twilio.rest import Client
from .models import ScheduledWhatsApp
from django.conf import settings


@shared_task(bind=True)
def send_scheduled_email(self, email_id):
    try:
        email = ScheduledEmail.objects.get(id=email_id)

        if email.sent:
            return "Already sent"

        send_mail(
            subject=email.subject,
            message=email.body,
            from_email=None,  # uses DEFAULT_FROM_EMAIL
            recipient_list=[email.to_email],
            fail_silently=False,
        )

        # 🔥 THIS IS CRITICAL

        email.sent = True
        email.sent_at = timezone.now()
        email.save(update_fields=["sent", "sent_at"])

        return "Email sent"

    except Exception as e:
        raise self.retry(exc=e, countdown=10, max_retries=3)



@shared_task(bind=True)
def send_scheduled_whatsapp(self, whatsapp_id):
    try:
        msg = ScheduledWhatsApp.objects.get(id=whatsapp_id)

        if msg.sent:
            return "Already sent"

        # Twilio sandbox
        account_sid = "you own"
        auth_token = "you own"
        sandbox_number = "you own"
        client = Client(account_sid, auth_token)

        # Send message
        message_resp = client.messages.create(
            body=msg.message,
            from_=sandbox_number,
            to=f"whatsapp:{msg.to_number}"
        )

        # Update DB in server-local timezone
        msg.sent = True
        msg.sent_at = timezone.localtime()
        msg.error = ""
        msg.save(update_fields=["sent", "sent_at", "error"])

        return f"WhatsApp sent! SID: {message_resp.sid}"

    except Exception as e:
        try:
            msg.error = str(e)
            msg.save(update_fields=["error"])
        except:
            pass
        raise self.retry(exc=e, countdown=10, max_retries=3)