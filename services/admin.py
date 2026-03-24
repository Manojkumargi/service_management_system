from django.contrib import admin
from .models import ServiceRequest, ServiceAssignment

@admin.register(ServiceRequest)
class ServiceRequestAdmin(admin.ModelAdmin):
    list_display = ('service_type', 'purifier_model', 'customer', 'status', 'priority', 'created_at')
    list_filter = ('service_type', 'status', 'priority', 'created_at')
    search_fields = ('service_type', 'purifier_model', 'issue_category', 'customer__user__username', 'description')

@admin.register(ServiceAssignment)
class ServiceAssignmentAdmin(admin.ModelAdmin):
    list_display = ('service_request', 'technician', 'status', 'assigned_at')
    list_filter = ('status', 'assigned_at')
