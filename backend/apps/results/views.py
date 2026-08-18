from rest_framework import viewsets, filters
from .models import ElectionResult, ElectionConstituencySummary
from .serializers import ElectionResultSerializer, ElectionConstituencySummarySerializer
from backend.common.permissions import IsAdminOrReadOnly


class ElectionResultViewSet(viewsets.ModelViewSet):
    queryset = ElectionResult.objects.select_related('election','constituency','candidate').all()
    serializer_class = ElectionResultSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['candidate__name','constituency__name']
    ordering_fields = ['votes','vote_share','position','winning_margin']

    def get_queryset(self):
        qs = super().get_queryset()
        election = self.request.query_params.get('election')
        year = self.request.query_params.get('year')
        constituency = self.request.query_params.get('constituency')
        district = self.request.query_params.get('district')
        party = self.request.query_params.get('party')
        candidate = self.request.query_params.get('candidate')
        if election:
            qs = qs.filter(election_id=election)
        if year:
            qs = qs.filter(election__year=year)
        if constituency:
            qs = qs.filter(constituency_id=constituency)
        if district:
            qs = qs.filter(constituency__district__iexact=district)
        if party:
            qs = qs.filter(candidate__party_id=party)
        if candidate:
            qs = qs.filter(candidate_id=candidate)
        return qs


class ElectionConstituencySummaryViewSet(viewsets.ModelViewSet):
    queryset = ElectionConstituencySummary.objects.select_related('election','constituency','winner').all()
    serializer_class = ElectionConstituencySummarySerializer
    permission_classes = [IsAdminOrReadOnly]
