from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard_router, name='dashboard'),
    path('admin/', views.admin_dashboard, name='admin_dashboard'),
    path('technician/', views.technician_dashboard, name='technician_dashboard'),
    path('customer/', views.customer_dashboard, name='customer_dashboard'),
]
