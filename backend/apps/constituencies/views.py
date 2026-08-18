from rest_framework import viewsets, permissions, filters
from .models import Constituency
from .serializers import ConstituencySerializer
from backend.common.permissions import IsAdminOrReadOnly


class ConstituencyViewSet(viewsets.ModelViewSet):
    queryset = Constituency.objects.all()
    serializer_class = ConstituencySerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name']
    ordering_fields = ['constituency_number','name','district']

    def get_queryset(self):
        qs = super().get_queryset()
        district = self.request.query_params.get('district')
        reserved = self.request.query_params.get('reserved_category')
        number = self.request.query_params.get('constituency_number')
        if district:
            qs = qs.filter(district__iexact=district)
        if reserved:
            qs = qs.filter(reserved_category__iexact=reserved)
        if number:
            qs = qs.filter(constituency_number=number)
        return qs
