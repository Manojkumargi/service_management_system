from django import forms
from .models import ServiceRequest, ServiceAssignment
from technicians.models import Technician

class ServiceRequestForm(forms.ModelForm):
    class Meta:
        model = ServiceRequest
        fields = ['service_type', 'purifier_model', 'issue_category', 'description', 'image', 'priority']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'purifier_model': forms.TextInput(attrs={'placeholder': 'e.g., RO+UV 10L'}),
            'issue_category': forms.TextInput(attrs={'placeholder': 'e.g., Leaking, Low Pressure'}),
        }

class ServiceAssignmentForm(forms.ModelForm):
    technician = forms.ModelChoiceField(
        queryset=Technician.objects.filter(is_available=True),
        empty_label="Select a Technician"
    )

    class Meta:
        model = ServiceAssignment
        fields = ['technician']

class ServiceStatusUpdateForm(forms.ModelForm):
    class Meta:
        model = ServiceRequest
        fields = ['status']
        widgets = {
            # Only allow specific statuses for technician
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['status'].choices = [
            ('Assigned', 'Assigned'),
            ('In Progress', 'In Progress'),
            ('Completed', 'Completed')
        ]
