from rest_framework import serializers

class IdeaAPISerializer(serializers.Serializer):
    description = serializers.CharField()