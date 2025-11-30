import os
import sys
import django

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_htmx_coding_challenge.settings')
django.setup()

from accounts_app.forms import EditUserForm
from django.contrib.auth import get_user_model

User = get_user_model()

def test_profile_form():
    """Test the profile form validation"""
    # Get the user
    try:
        user = User.objects.get(email="eif25gvano@demo.org")
        print(f"User found: {user.email}")
        print(f"Current first_name: '{user.first_name}'")
        print(f"Current last_name: '{user.last_name}'")
        print(f"Current occupation: '{user.occupation}'")
        
        # Test form validation with current data
        form_data = {
            'first_name': user.first_name,
            'last_name': user.last_name,
            'occupation': user.occupation
        }
        
        print("\nTesting form with current data:")
        form = EditUserForm(form_data, instance=user)
        print(f"Form is valid: {form.is_valid()}")
        if not form.is_valid():
            print(f"Form errors: {form.errors}")
        else:
            print("Form validation passed!")
            
        # Test with empty data
        print("\nTesting form with empty data:")
        empty_form = EditUserForm({'first_name': '', 'last_name': '', 'occupation': ''}, instance=user)
        print(f"Empty form is valid: {empty_form.is_valid()}")
        if not empty_form.is_valid():
            print(f"Empty form errors: {empty_form.errors}")
        else:
            print("Empty form validation passed!")
            
        # Test form saving
        if form.is_valid():
            print("\nTesting form save:")
            try:
                form.save()
                print("Form saved successfully!")
            except Exception as e:
                print(f"Error saving form: {e}")
            
    except User.DoesNotExist:
        print("User not found")

if __name__ == "__main__":
    test_profile_form()