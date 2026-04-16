from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.shortcuts import get_object_or_404
from apps.pins.models import Pin, Like, Save
from .serializers import PinSerializer

class PinDetailAPIView(generics.RetrieveAPIView):
    queryset = Pin.objects.all()
    serializer_class = PinSerializer
    permission_classes = [IsAuthenticated]

class ToggleLikeView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        pin = get_object_or_404(Pin, pk=pk)
        like, created = Like.objects.get_or_create(user=request.user, pin=pin)
        if not created:
            like.delete()
            liked = False
        else:
            liked = True
        return Response({
            'liked': liked,
            'likes_count': pin.likes.count()
        }, status=status.HTTP_200_OK)

class ToggleSaveView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        pin = get_object_or_404(Pin, pk=pk)
        save, created = Save.objects.get_or_create(user=request.user, pin=pin)
        if not created:
            save.delete()
            saved = False
        else:
            saved = True
        return Response({
            'saved': saved,
            'saves_count': pin.saves.count()
        }, status=status.HTTP_200_OK)