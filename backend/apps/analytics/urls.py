from django.urls import path
from .views import PartyTrendsView, TurnoutTrendsView, VoteShareView, WinningMarginsView, SwingConstituenciesView

urlpatterns = [
	path('party-trends/', PartyTrendsView.as_view(), name='party-trends'),
	path('turnout-trends/', TurnoutTrendsView.as_view(), name='turnout-trends'),
	path('vote-share/', VoteShareView.as_view(), name='vote-share'),
	path('winning-margins/', WinningMarginsView.as_view(), name='winning-margins'),
	path('swing-constituencies/', SwingConstituenciesView.as_view(), name='swing-constituencies'),
]

