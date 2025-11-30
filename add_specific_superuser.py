import os
import sys
import django

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_htmx_coding_challenge.settings')
django.setup()

from django.contrib.auth import get_user_model
import hashlib
import secrets

User = get_user_model()

def make_password(password):
    """Simple password hashing function compatible with Django"""
    # This mimics Django's password hashing
    salt = secrets.token_hex(16)
    hashed = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt.encode('utf-8'), 100000)
    return f"pbkdf2_sha256$100000${salt}${hashed.hex()}"

def add_specific_superuser():
    """Add the specific superuser with the requested credentials"""
    email = "eif25gvano@demo.org"
    password = "$r#bD4I$s1Z!"
    
    # Check if user already exists
    if User.objects.filter(email=email).exists():
        print(f"User with email {email} already exists")
        user = User.objects.get(email=email)
        print(f"User ID: {user.id}")
        return user
    
    # Hash the password
    hashed_password = make_password(password)
    
    # Create superuser
    try:
        user = User.objects.create(
            email=email,
            first_name="Admin",
            last_name="User",
            is_active=True,
            is_staff=True,
            is_superuser=True,
            password=hashed_password
        )
        print(f"Superuser created successfully!")
        print(f"Email: {email}")
        print(f"Password: {password}")
        print("PLEASE SAVE THESE CREDENTIALS IN A SECURE LOCATION")
        return user
    except Exception as e:
        print(f"Error creating superuser: {e}")
        return None

if __name__ == "__main__":
    add_specific_superuser()