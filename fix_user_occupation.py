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

def fix_user_occupation():
    """Fix the user's occupation to fit within the 15 character limit"""
    email = "eif25gvano@demo.org"
    
    try:
        # Try to get the user
        user = User.objects.get(email=email)
        print(f"User found: {user.email}")
        print(f"Current occupation: '{user.occupation}' (length: {len(user.occupation)})")
        
        # Truncate occupation to fit within 15 characters
        if len(user.occupation) > 15:
            user.occupation = user.occupation[:15]
            user.save()
            print(f"Occupation updated to: '{user.occupation}' (length: {len(user.occupation)})")
        else:
            print("Occupation is already within limit")
            
    except User.DoesNotExist:
        print(f"User with email {email} does not exist in the database")

if __name__ == "__main__":
    fix_user_occupation()