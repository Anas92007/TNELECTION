from rest_framework import viewsets, filters
from .models import Prediction
from .serializers import PredictionSerializer
from backend.common.permissions import IsAdminOrReadOnly
from .services import PredictionService


class PredictionViewSet(viewsets.ModelViewSet):
    queryset = Prediction.objects.select_related('election','constituency','predicted_party').all()
    serializer_class = PredictionSerializer
    permission_classes = [IsAdminOrReadOnly]
    filter_backends = [filters.OrderingFilter, filters.SearchFilter]
    search_fields = ['model_name','feature_version']
    ordering_fields = ['prediction_date','probability']

    # For now, POST creates a placeholder prediction record via standard serializer.
    # Future: integrate PredictionService to call external ML module.
