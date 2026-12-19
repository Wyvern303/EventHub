import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from events.models import Category
from accounts.models import User

Category.objects.get_or_create(slug='web-dev', defaults={'name': 'Web Development'})
if os.getenv('DEMO_PASSWORD') and not User.objects.filter(email='demo@example.org').exists():
    User.objects.create_user('demo@example.org', os.environ['DEMO_PASSWORD'], first_name='Demo')
