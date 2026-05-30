from django.urls import include, path
from rest_framework.routers import DefaultRouter

from apps.matchmaking.api.views import PersonViewSet


router = DefaultRouter()
router.register(r"persons", PersonViewSet, basename="person")

urlpatterns = [
    path("", include(router.urls)),
]