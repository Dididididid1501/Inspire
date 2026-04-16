from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from apps.pins.models import Pin, Save


@login_required
def profile(request):
    user = request.user
    created_pins = Pin.objects.filter(author=user).order_by('-created_at')
    saved_pins = Pin.objects.filter(saves__user=user).order_by('-saves__created_at')

    context = {
        'profile_user': user,
        'created_pins': created_pins,
        'saved_pins': saved_pins,
    }
    return render(request, 'accounts/profile.html', context)