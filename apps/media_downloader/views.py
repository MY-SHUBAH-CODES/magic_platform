from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import MediaDownload
from .tasks import process_media

class MediaDownloadAPI(APIView):
    def post(self, request):
        obj = MediaDownload.objects.create(
            user=request.user,
            url=request.data['url']
        )
        process_media.delay(obj.id)
        return Response({'status': 'processing'})
