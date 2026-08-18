from django.contrib import admin
from .models import Prediction


@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):
    list_display = ('id','election','constituency','model_name','predicted_party','probability','status')
    list_filter = ('election','model_name','status')
    search_fields = ('model_name','feature_version')
