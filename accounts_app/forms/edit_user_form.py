from django import forms

from accounts_app.models import User


class EditUserForm(forms.ModelForm):
    first_name = forms.CharField(max_length=255, required=False)
    last_name = forms.CharField(max_length=255, required=False)
    occupation = forms.CharField(max_length=15, required=False)
    
    class Meta:
        model = User
        fields = ["first_name", "last_name", "occupation"]
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Set placeholders and other attributes
        self.fields['first_name'].widget.attrs.update({'placeholder': 'First Name'})
        self.fields['last_name'].widget.attrs.update({'placeholder': 'Last Name'})
        self.fields['occupation'].widget.attrs.update({'placeholder': 'Occupation'})