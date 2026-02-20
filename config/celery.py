from celery import Celery
import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

app = Celery("config")
app.config_from_object("django.conf:settings", namespace="CELERY")

# ✅ Auto-discover tasks
app.autodiscover_tasks(["apps.scheduler"])
