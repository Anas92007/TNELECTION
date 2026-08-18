from django.contrib import admin
from .models import Election


@admin.register(Election)
class ElectionAdmin(admin.ModelAdmin):
    list_display = ('id','year','name','election_type','election_date','status')
    search_fields = ('name','year')
    ordering = ('-year','name')
