from django.shortcuts import render

# Create your views here.
from rest_framework.decorators import api_view,permission_classes
from rest_framework.permissions import IsAuthenticated
from app.serializers import *
from rest_framework.response import Response

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def SchoolApiview(request):
    QSLSO=School.objects.all()
    JSO=SchoolMS(QSLSO,many=True)
    jd=JSO.data
    return Response(jd)