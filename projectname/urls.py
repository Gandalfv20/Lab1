from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("witaj.urls")),  # <-- dzięki temu wszystkie ścieżki są w witaj/urls.py
]
