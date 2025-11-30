import os
import sys
import django

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_htmx_coding_challenge.settings')
django.setup()

from django.contrib.auth import get_user_model
import random
import string

User = get_user_model()

def generate_random_email():
    """Generate a random email address"""
    username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
    domain = random.choice(['example.com', 'test.com', 'demo.org', 'sample.net'])
    return f"{username}@{domain}"

def generate_random_password(length=12):
    """Generate a random password"""
    characters = string.ascii_letters + string.digits + "!@#$%^&*"
    return ''.join(random.choices(characters, k=length))

def clean_and_create_superuser():
    """Remove personal superusers and create a new clean one"""
    # Personal emails to remove
    personal_emails = [
        'kentgalleros054@gmail.com',
        'kentgalleros047@gmail.com'
    ]
    
    # Remove personal superusers
    for email in personal_emails:
        try:
            user = User.objects.get(email=email)
            user.delete()
            print(f"Deleted superuser with personal email: {email}")
        except User.DoesNotExist:
            print(f"No user found with email: {email}")
    
    # Check if any superuser exists
    superusers = User.objects.filter(is_superuser=True)
    
    if superusers.exists():
        print("Remaining superusers:")
        for user in superusers:
            print(f"- Email: {user.email}, Name: {user.get_full_name()}")
    else:
        print("No superusers found. Creating a new clean one...")
        
    # Generate random credentials
    email = generate_random_email()
    password = generate_random_password()
    
    # Create superuser
    try:
        user = User.objects.create_superuser(
            email=email,
            password=password,
            first_name="Admin",
            last_name="User"
        )
        print(f"New superuser created successfully!")
        print(f"Email: {email}")
        print(f"Password: {password}")
        print("PLEASE SAVE THESE CREDENTIALS IN A SECURE LOCATION")
        
        # Save to credentials file
        with open('superuser_credentials.py', 'w') as f:
            f.write(f'''# Superuser Credentials
# --------------------
# These are the randomly generated credentials for the Django superuser

SUPERUSER_EMAIL = "{email}"
SUPERUSER_PASSWORD = "{password}"

# Note: For security reasons, you should change the password after first login
# and store these credentials in a secure location
''')
            
    except Exception as e:
        print(f"Error creating superuser: {e}")

if __name__ == "__main__":
    clean_and_create_superuser()