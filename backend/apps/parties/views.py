from rest_framework import viewsets, filters
from .models import Party
from .serializers import PartySerializer
from backend.common.permissions import IsAdminOrReadOnly


class PartyViewSet(viewsets.ModelViewSet):
    queryset = Party.objects.all()
    serializer_class = PartySerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name','abbreviation']
    ordering_fields = ['name','party_code']
