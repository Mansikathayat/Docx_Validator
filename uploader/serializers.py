from rest_framework import serializers

class DocxUploadSerializer(serializers.Serializer):
    file = serializers.FileField()