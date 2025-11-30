import os
import django

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_htmx_coding_challenge.settings')
django.setup()

# Create superuser
from accounts_app.models import User

if not User.objects.filter(email='test@example.com').exists():
    User.objects.create_superuser(
        email='test@example.com',
        password='testpassword',
        first_name='Test',
        last_name='User'
    )
    print('Superuser created successfully!')
else:
    print('Superuser already exists!')