from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Sum, Avg, F
from apps.results.models import ElectionResult, ElectionConstituencySummary
from apps.parties.models import Party
from apps.elections.models import Election
from .serializers import SimpleAnalyticsSerializer


class PartyTrendsView(APIView):
    def get(self, request, format=None):
        year = request.query_params.get('year')
        qs = ElectionResult.objects.all()
        if year:
            qs = qs.filter(election__year=year)
        agg = qs.values('candidate__party__name').annotate(total_votes=Sum('votes')).order_by('-total_votes')
        data = [{'party': a['candidate__party__name'], 'total_votes': a['total_votes']} for a in agg]
        return Response({'success': True, 'data': data, 'message': 'Party trends retrieved'}, status=status.HTTP_200_OK)


class TurnoutTrendsView(APIView):
    def get(self, request, format=None):
        qs = ElectionConstituencySummary.objects.all()
        data = qs.values('election__year').annotate(avg_turnout=Avg('turnout_percentage')).order_by('election__year')
        data = [{'year': d['election__year'], 'avg_turnout': d['avg_turnout']} for d in data]
        return Response({'success': True, 'data': data, 'message': 'Turnout trends retrieved'}, status=status.HTTP_200_OK)


class VoteShareView(APIView):
    def get(self, request, format=None):
        election = request.query_params.get('election')
        qs = ElectionResult.objects.all()
        if election:
            qs = qs.filter(election_id=election)
        agg = qs.values('candidate__party__name').annotate(votes=Sum('votes')).order_by('-votes')
        total_votes = qs.aggregate(total=Sum('votes'))['total'] or 0
        data = []
        for a in agg:
            share = (a['votes'] / total_votes * 100) if total_votes else None
            data.append({'party': a['candidate__party__name'], 'votes': a['votes'], 'vote_share': share})
        return Response({'success': True, 'data': data, 'message': 'Vote share retrieved'}, status=status.HTTP_200_OK)


class WinningMarginsView(APIView):
    def get(self, request, format=None):
        qs = ElectionConstituencySummary.objects.filter(winning_margin__isnull=False)
        data = qs.values('election__year','constituency__name','winner__name','winning_margin').order_by('-election__year')
        return Response({'success': True, 'data': list(data), 'message': 'Winning margins retrieved'}, status=status.HTTP_200_OK)


class SwingConstituenciesView(APIView):
    def get(self, request, format=None):
        # Basic heuristic: constituencies with winners changing across elections
        constituency_year_winners = ElectionConstituencySummary.objects.values('constituency_id','constituency__name','election__year','winner__name').order_by('constituency_id','election__year')
        # Group in-memory to find constituencies with different winners over time
        swing = {}
        for row in constituency_year_winners:
            cid = row['constituency_id']
            swing.setdefault(cid, set()).add(row['winner__name'])
        data = []
        for cid, winners in swing.items():
            if len(winners) > 1:
                name = next((r['constituency__name'] for r in constituency_year_winners if r['constituency_id']==cid), None)
                data.append({'constituency_id': cid, 'constituency': name, 'unique_winners': len(winners)})
        return Response({'success': True, 'data': data, 'message': 'Swing constituencies retrieved'}, status=status.HTTP_200_OK)
