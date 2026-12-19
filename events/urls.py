from rest_framework.routers import SimpleRouter
from .views import CategoryViewSet, EventViewSet

router = SimpleRouter()
router.register('events', EventViewSet, basename='event')
router.register('categories', CategoryViewSet)
urlpatterns = router.urls
