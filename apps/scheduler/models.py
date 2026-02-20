from django.db import models

# Create your models here.
from django.db import models
from django.conf import settings

class ScheduledEmail(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    to_email = models.EmailField()
    subject = models.CharField(max_length=255)
    body = models.TextField()
    scheduled_at = models.DateTimeField()
    sent = models.BooleanField(default=False)

    # ✅ ADD THIS
    sent_at = models.DateTimeField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.to_email} - {self.subject}"
    


class ScheduledWhatsApp(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    to_number = models.CharField(max_length=20)   # Receiver number
    message = models.TextField()                  # WhatsApp message
    scheduled_at = models.DateTimeField()         # When to send
    sent = models.BooleanField(default=False)    # Has it been sent?
    sent_at = models.DateTimeField(null=True, blank=True)  # Time sent
    error = models.TextField(blank=True)          # Store any error

    def __str__(self):
        return f"{self.to_number} - {self.scheduled_at}"