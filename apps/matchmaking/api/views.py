from rest_framework import viewsets

from apps.matchmaking.api.serializers import PersonSerializer
from apps.matchmaking.models import Person


class PersonViewSet(viewsets.ModelViewSet):
    queryset = Person.objects.prefetch_related("preference_links__option").all()
    serializer_class = PersonSerializer

    def get_queryset(self):
        return super().get_queryset().order_by("name", "id")