from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('allauth.urls')),                # ← обязательно
    path('accounts/', include('apps.accounts.urls', namespace='accounts')),  # наш профиль
    path('', include('apps.pins.urls', namespace='pins')),
    path('api/', include('apps.api.urls', namespace='api')),
    path('search/', include('apps.search.urls', namespace='search')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)