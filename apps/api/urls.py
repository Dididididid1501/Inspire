from django.urls import path
from .views import PinDetailAPIView, ToggleLikeView, ToggleSaveView

app_name = 'api'

urlpatterns = [
    path('pins/<int:pk>/', PinDetailAPIView.as_view(), name='pin_detail'),
    path('pins/<int:pk>/like/', ToggleLikeView.as_view(), name='toggle_like'),
    path('pins/<int:pk>/save/', ToggleSaveView.as_view(), name='toggle_save'),
]