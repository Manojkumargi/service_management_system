from django.contrib import admin
from .models import Technician

@admin.register(Technician)
class TechnicianAdmin(admin.ModelAdmin):
    list_display = ('user', 'specialization', 'phone', 'is_available')
    list_filter = ('is_available',)
    search_fields = ('user__username', 'specialization')
