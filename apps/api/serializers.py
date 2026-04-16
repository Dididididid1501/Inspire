from rest_framework import serializers
from apps.pins.models import Pin

class PinSerializer(serializers.ModelSerializer):
    author_name = serializers.CharField(source='author.username', read_only=True)
    image_url = serializers.ImageField(source='image', read_only=True)
    likes_count = serializers.IntegerField(source='likes.count', read_only=True)
    saves_count = serializers.IntegerField(source='saves.count', read_only=True)

    class Meta:
        model = Pin
        fields = ['id', 'title', 'description', 'image_url', 'author_name',
                  'likes_count', 'saves_count']