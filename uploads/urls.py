from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from uploads.views import home
from uploads.views import healt



urlpatterns = [
    path('', home, name='home'),
    path('admin/', admin.site.urls),
    path('uploads/', include('uploads.urls')),
    path("health/", health),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)