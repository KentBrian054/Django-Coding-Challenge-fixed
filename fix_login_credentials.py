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

def fix_credentials():
    """Fix the login credentials by setting the correct password"""
    email = "eif25gvano@demo.org"
    password = "$r#bD4I$s1Z!"
    
    try:
        # Try to get the user
        user = User.objects.get(email=email)
        print(f"User found: {user.email}")
        print(f"User ID: {user.id}")
        
        # Set the correct password
        user.set_password(password)
        user.save()
        
        print("Password updated successfully!")
        print(f"Email: {email}")
        print(f"Password: {password}")
        print("You should now be able to log in with these credentials")
            
    except User.DoesNotExist:
        print(f"User with email {email} does not exist in the database")
        print("Creating user with correct credentials...")
        create_user_with_credentials(email, password)

def create_user_with_credentials(email, password):
    """Create the user with the exact credentials"""
    try:
        user = User.objects.create_superuser(
            email=email,
            password=password,
            first_name="Admin",
            last_name="User"
        )
        print(f"User created successfully!")
        print(f"Email: {email}")
        print(f"Password: {password}")
        print("You should now be able to log in with these credentials")
    except Exception as e:
        print(f"Error creating user: {e}")

if __name__ == "__main__":
    fix_credentials()