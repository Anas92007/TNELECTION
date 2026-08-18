from rest_framework.routers import DefaultRouter
from .views import ConstituencyViewSet

router = DefaultRouter()
router.register(r'', ConstituencyViewSet, basename='constituency')

urlpatterns = router.urls
