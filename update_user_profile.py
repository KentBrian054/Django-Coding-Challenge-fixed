import os
import sys
import django

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_htmx_coding_challenge.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

def update_user_profile():
    """Update the user's profile information"""
    email = "eif25gvano@demo.org"
    
    try:
        # Try to get the user
        user = User.objects.get(email=email)
        print(f"User found: {user.email}")
        print(f"Current name: {user.first_name} {user.last_name}")
        print(f"Current full name: {user.full_name}")
        
        # Update the user's first and last name
        user.first_name = "Admin"
        user.last_name = "Administrator"
        user.occupation = "System Administrator"
        user.save()
        
        print("User profile updated successfully!")
        print(f"New name: {user.first_name} {user.last_name}")
        print(f"New full name: {user.full_name}")
        print(f"Occupation: {user.occupation}")
            
    except User.DoesNotExist:
        print(f"User with email {email} does not exist in the database")

if __name__ == "__main__":
    update_user_profile()