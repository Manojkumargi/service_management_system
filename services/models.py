from django.db import models
from customers.models import Customer
from technicians.models import Technician

class ServiceRequest(models.Model):
    PRIORITY_CHOICES = (
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
    )
    STATUS_CHOICES = (
        ('Pending', 'Pending'),
        ('Assigned', 'Assigned'),
        ('In Progress', 'In Progress'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    )
    
    SERVICE_TYPE_CHOICES = (
        ('Installation', 'Installation'),
        ('Routine Maintenance', 'Routine Maintenance (Filter Change)'),
        ('Repair', 'Repair'),
        ('AMC Visit', 'AMC (Annual Maintenance Contract) Visit'),
    )
    
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='requests')
    service_type = models.CharField(max_length=100, choices=SERVICE_TYPE_CHOICES)
    purifier_model = models.CharField(max_length=100, blank=True, null=True, help_text="e.g., RO+UV 10L, Under-sink RO")
    issue_category = models.CharField(max_length=100, blank=True, null=True, help_text="e.g., Leaking, Low Pressure, Strange Taste/Odor")
    description = models.TextField()
    image = models.ImageField(upload_to='service_images/', blank=True, null=True)
    priority = models.CharField(max_length=20, choices=PRIORITY_CHOICES, default='Medium')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.service_type} - {self.customer.user.username}"


class ServiceAssignment(models.Model):
    ASSIGNMENT_STATUS_CHOICES = (
        ('Active', 'Active'),
        ('Completed', 'Completed'),
        ('Reassigned', 'Reassigned'),
    )
    
    service_request = models.OneToOneField(ServiceRequest, on_delete=models.CASCADE, related_name='assignment')
    technician = models.ForeignKey(Technician, on_delete=models.CASCADE, related_name='assignments')
    assigned_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=ASSIGNMENT_STATUS_CHOICES, default='Active')

    def __str__(self):
        return f"Assignment: {self.service_request.service_type} -> {self.technician.user.username}"
