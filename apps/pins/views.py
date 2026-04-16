from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from .models import Pin
from .forms import PinForm

def index(request):
    pins_list = Pin.objects.all().order_by('-created_at')
    paginator = Paginator(pins_list, 12)
    page_number = request.GET.get('page')
    pins = paginator.get_page(page_number)
    return render(request, 'pins/index.html', {'pins': pins})

@login_required
def pin_create(request):
    if request.method == 'POST':
        form = PinForm(request.POST, request.FILES)
        if form.is_valid():
            pin = form.save(commit=False)
            pin.author = request.user
            pin.save()
            return redirect('pins:index')
    else:
        form = PinForm()
    return render(request, 'pins/pin_form.html', {'form': form})