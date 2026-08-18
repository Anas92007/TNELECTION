from django.contrib import admin
from .models import Party


@admin.register(Party)
class PartyAdmin(admin.ModelAdmin):
    list_display = ('name','abbreviation','party_code','active')
    search_fields = ('name','abbreviation','party_code')
    list_filter = ('active',)
    ordering = ('name',)
