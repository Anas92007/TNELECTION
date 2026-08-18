from rest_framework import viewsets, filters
from .models import Candidate
from .serializers import CandidateSerializer
from backend.common.permissions import IsAdminOrReadOnly


class CandidateViewSet(viewsets.ModelViewSet):
    queryset = Candidate.objects.select_related('party','constituency','election').all()
    serializer_class = CandidateSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name']
    ordering_fields = ['name','candidate_number']

    def get_queryset(self):
        qs = super().get_queryset()
        election = self.request.query_params.get('election')
        constituency = self.request.query_params.get('constituency')
        party = self.request.query_params.get('party')
        if election:
            qs = qs.filter(election_id=election)
        if constituency:
            qs = qs.filter(constituency_id=constituency)
        if party:
            qs = qs.filter(party_id=party)
        return qs
