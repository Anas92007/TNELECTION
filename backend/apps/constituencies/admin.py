from django.contrib import admin
from .models import Constituency


@admin.register(Constituency)
class ConstituencyAdmin(admin.ModelAdmin):
    list_display = ('constituency_number','name','district','reserved_category')
    search_fields = ('name','district')
    list_filter = ('district','reserved_category')
    ordering = ('constituency_number',)
