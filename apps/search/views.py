from django.shortcuts import render
from django.db.models import Q
from apps.pins.models import Pin


def search(request):
    query = request.GET.get('q', '')
    results = []
    if query:
        results = Pin.objects.filter(
            Q(title__icontains=query) | Q(description__icontains=query)
        ).distinct().order_by('-created_at')

    context = {
        'query': query,
        'results': results,
    }
    return render(request, 'search/search.html', context)