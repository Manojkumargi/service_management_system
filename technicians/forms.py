from django import forms
from .models import Technician
from accounts.models import User

class TechnicianCreationForm(forms.ModelForm):
    first_name = forms.CharField(max_length=150)
    last_name = forms.CharField(max_length=150)
    email = forms.EmailField(required=True)
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = Technician
        fields = ['phone', 'specialization', 'is_available']

    def save(self, commit=True):
        user = User.objects.create_user(
            username=self.cleaned_data['username'],
            email=self.cleaned_data['email'],
            password=self.cleaned_data['password'],
            first_name=self.cleaned_data['first_name'],
            last_name=self.cleaned_data['last_name'],
            role='Technician'
        )
        technician = super().save(commit=False)
        technician.user = user
        if commit:
            technician.save()
        return technician
