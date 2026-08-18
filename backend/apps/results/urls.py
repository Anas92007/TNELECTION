from rest_framework.routers import DefaultRouter
from .views import ElectionResultViewSet, ElectionConstituencySummaryViewSet

router = DefaultRouter()
router.register(r'', ElectionResultViewSet, basename='result')
router.register(r'summaries', ElectionConstituencySummaryViewSet, basename='result-summary')

urlpatterns = router.urls
