from django.db import models

# Create your models here.
from django.db import models
from django.conf import settings

class MediaDownload(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    url = models.URLField()
    status = models.CharField(max_length=20, default='pending')
    file_path = models.CharField(max_length=255, blank=True)
