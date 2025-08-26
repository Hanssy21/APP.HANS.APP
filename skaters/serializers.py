from rest_framework import serializers
from .models import Skater, Truco

class SkaterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skater
        fields = "__all__"

class TrucoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Truco
        fields = "__all__"
