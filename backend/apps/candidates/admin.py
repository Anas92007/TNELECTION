from django.contrib import admin
from .models import Candidate


@admin.register(Candidate)
class CandidateAdmin(admin.ModelAdmin):
    list_display = ('name','party','constituency','election')
    search_fields = ('name',)
    list_filter = ('party','election')
    ordering = ('name',)
