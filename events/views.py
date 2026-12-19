from rest_framework import permissions, viewsets
from .models import Category, Event
from .serializers import CategorySerializer, EventSerializer


class OwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        return (request.method in permissions.SAFE_METHODS
                or obj.organizer_id == request.user.pk or request.user.is_staff)


class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.order_by('name')
    serializer_class = CategorySerializer


class EventViewSet(viewsets.ModelViewSet):
    serializer_class = EventSerializer
    permission_classes = [permissions.IsAuthenticated, OwnerOrReadOnly]

    def get_queryset(self):
        events = Event.objects.with_details().order_by('pk')
        if self.action != 'list':
            return events
        events = events.active()
        params = self.request.query_params
        if params.get('category'):
            events = events.filter(category__slug=params['category'])
        if params.get('deals') == 'true':
            events = events.deals()
        if params.get('overbooked') == 'true':
            events = events.overbooked()
        return events

    def perform_create(self, serializer):
        serializer.save(organizer=self.request.user)
