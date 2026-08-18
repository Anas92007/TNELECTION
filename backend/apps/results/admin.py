from django.contrib import admin
from .models import ElectionResult, ElectionConstituencySummary


@admin.register(ElectionResult)
class ElectionResultAdmin(admin.ModelAdmin):
    list_display = ('election','constituency','candidate','votes','vote_share','position','is_winner')
    search_fields = ('candidate__name','constituency__name')
    list_filter = ('election','constituency')
    ordering = ('-votes',)


@admin.register(ElectionConstituencySummary)
class ElectionConstituencySummaryAdmin(admin.ModelAdmin):
    list_display = ('election','constituency','winner','votes_polled','turnout_percentage')
    search_fields = ('constituency__name',)
    list_filter = ('election',)
