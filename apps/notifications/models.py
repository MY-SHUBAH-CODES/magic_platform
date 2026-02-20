from django.db import models
from django.utils import timezone
import pytz

class WhatsAppInbound(models.Model):
    from_number = models.CharField(max_length=25)
    message = models.TextField()

    received_at_utc = models.DateTimeField(default=timezone.now)
    received_at_ist = models.DateTimeField(editable=False)

    def save(self, *args, **kwargs):
        ist = pytz.timezone("Asia/Kolkata")
        self.received_at_ist = self.received_at_utc.astimezone(ist)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.from_number} - {self.received_at_ist}"
