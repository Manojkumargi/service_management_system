from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User
from customers.models import Customer

class CustomerRegistrationForm(UserCreationForm):
    phone = forms.CharField(max_length=20, required=False)
    address = forms.CharField(widget=forms.Textarea(attrs={'rows': 3}), required=False)

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'first_name', 'last_name', 'email')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.role = 'Customer'
        if commit:
            user.save()
            Customer.objects.create(
                user=user,
                phone=self.cleaned_data.get('phone'),
                address=self.cleaned_data.get('address')
            )
        return user
