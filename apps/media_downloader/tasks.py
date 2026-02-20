from celery import shared_task
from .models import MediaDownload

@shared_task
def process_media(download_id):
    download = MediaDownload.objects.get(id=download_id)
    # placeholder logic
    download.status = 'completed'
    download.file_path = '/tmp/file.mp3'
    download.save()
