from rest_framework import viewsets
from .models import Skater, Truco
from .serializers import SkaterSerializer, TrucoSerializer

class SkaterViewSet(viewsets.ModelViewSet):
    queryset = Skater.objects.all()
    serializer_class = SkaterSerializer

class TrucoViewSet(viewsets.ModelViewSet):
    queryset = Truco.objects.all()
    serializer_class = TrucoSerializer
