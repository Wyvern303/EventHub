from rest_framework import serializers
from .models import Category, Event


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'slug']


class EventSerializer(serializers.ModelSerializer):
    organizer = serializers.CharField(source='organizer.get_full_name', read_only=True)
    organizer_id = serializers.IntegerField(read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    attendee_count = serializers.SerializerMethodField()

    def get_attendee_count(self, event):
        return event.attendees.count()

    class Meta:
        model = Event
        fields = ['id', 'title', 'starts_at', 'category', 'category_name',
                  'organizer', 'organizer_id', 'price', 'max_capacity',
                  'is_active', 'attendee_count']
