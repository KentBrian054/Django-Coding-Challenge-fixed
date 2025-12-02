from django import forms

from accounts_app.models import User


class EditUserForm(forms.ModelForm):
    first_name = forms.CharField(max_length=255, required=True)
    last_name = forms.CharField(max_length=255, required=True)
    occupation = forms.CharField(max_length=100, required=True)
    
    class Meta:
        model = User
        fields = ["first_name", "last_name", "occupation"]
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Set placeholders and other attributes
        self.fields['first_name'].widget.attrs.update({'placeholder': 'First Name'})
        self.fields['last_name'].widget.attrs.update({'placeholder': 'Last Name'})
        self.fields['occupation'].widget.attrs.update({'placeholder': 'Occupation'})
        
    def clean_first_name(self):
        first_name = self.cleaned_data.get("first_name")
        if not first_name:
            raise forms.ValidationError("First name is required.")
        if len(first_name) < 2:
            raise forms.ValidationError("First name must be at least 2 characters long.")
        return first_name
    
    def clean_last_name(self):
        last_name = self.cleaned_data.get("last_name")
        if not last_name:
            raise forms.ValidationError("Last name is required.")
        if len(last_name) < 2:
            raise forms.ValidationError("Last name must be at least 2 characters long.")
        return last_name
    
    def clean_occupation(self):
        occupation = self.cleaned_data.get("occupation")
        if not occupation:
            raise forms.ValidationError("Occupation is required.")
        if len(occupation) < 3:
            raise forms.ValidationError("Occupation must be at least 3 characters long.")
        return occupation