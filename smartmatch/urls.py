"""URLs principales del proyecto SmartMatch."""

from django.contrib import admin
from django.urls import include, path


urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("apps.matchmaking.api.urls")),
]