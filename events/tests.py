from django.test import TestCase
from django.utils import timezone
from accounts.models import User
from .models import Category, Event
from .serializers import EventSerializer


class EventTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user('owner@example.org', 'demo-only')
        self.guest = User.objects.create_user('guest@example.org')
        web = Category.objects.create(name='Web', slug='web-dev')
        data = Category.objects.create(name='Data', slug='data')
        for name, category, price in [('Web', web, 80), ('Data', data, 50),
                                      ('Cheap', data, 49), ('Hidden', data, 60)]:
            Event.objects.create(title=name, category=category, price=price,
                                 starts_at=timezone.now(), organizer=self.owner,
                                 max_capacity=1, is_active=name != 'Hidden')

    def test_queries(self):
        with self.assertNumQueries(2):
            rows = EventSerializer(Event.objects.active().with_details(), many=True).data
            self.assertEqual(len(rows), 3)

    def test_deals(self):
        self.assertCountEqual(Event.objects.deals().values_list('title', flat=True),
                              ['Web', 'Cheap'])

    def test_capacity(self):
        event = Event.objects.get(title='Data')
        event.attendees.add(self.guest)
        self.assertFalse(Event.objects.overbooked().exists())
        event.attendees.add(self.owner)
        self.assertEqual(Event.objects.overbooked().get(), event)

    def test_permissions(self):
        from rest_framework.test import APIClient
        client = APIClient()
        self.assertEqual(client.get('/api/events/').status_code, 401)
        client.force_authenticate(self.guest)
        event = Event.objects.first()
        self.assertEqual(client.delete(f'/api/events/{event.pk}/').status_code, 403)
