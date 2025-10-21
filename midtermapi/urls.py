# midtermapi/urls.py

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Django Admin route
    path('admin/', admin.site.urls),
    
    # API entry point. All paths starting with 'api/' will go to studentapi.urls
    path('api/', include('studentapi.urls')),
]