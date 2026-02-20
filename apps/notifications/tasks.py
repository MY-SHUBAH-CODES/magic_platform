from apps.notifications.utils.whatsapp import send_whatsapp
from apps.users.models import User

def notify_user(user: User, message: str):
    if user.phone_number:
        send_whatsapp(user.phone_number, message)
