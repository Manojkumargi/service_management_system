from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from accounts.models import User
from customers.models import Customer
from technicians.models import Technician
from services.models import ServiceRequest, ServiceAssignment
from django.db.models import Count

@login_required
def dashboard_router(request):
    if request.user.role == 'Admin':
        return redirect('admin_dashboard')
    elif request.user.role == 'Technician':
        return redirect('technician_dashboard')
    else:
        return redirect('customer_dashboard')

@login_required
def admin_dashboard(request):
    if request.user.role != 'Admin':
        return redirect('dashboard')
        
    context = {
        'total_customers': Customer.objects.count(),
        'total_technicians': Technician.objects.count(),
        'total_requests': ServiceRequest.objects.count(),
        'completed_requests': ServiceRequest.objects.filter(status='Completed').count(),
        'pending_requests': ServiceRequest.objects.filter(status='Pending').count(),
        'recent_requests': ServiceRequest.objects.order_by('-created_at')[:5],
        # Chart Data
        'status_labels': ['Pending', 'Assigned', 'In Progress', 'Completed', 'Cancelled'],
        'status_data': [
            ServiceRequest.objects.filter(status='Pending').count(),
            ServiceRequest.objects.filter(status='Assigned').count(),
            ServiceRequest.objects.filter(status='In Progress').count(),
            ServiceRequest.objects.filter(status='Completed').count(),
            ServiceRequest.objects.filter(status='Cancelled').count(),
        ]
    }
    return render(request, 'dashboard/admin_dashboard.html', context)

@login_required
def technician_dashboard(request):
    if request.user.role != 'Technician':
        return redirect('dashboard')
        
    technician = request.user.technician_profile
    assignments = technician.assignments.all().order_by('-assigned_at')
    
    context = {
        'assignments': assignments,
    }
    return render(request, 'dashboard/technician_dashboard.html', context)

@login_required
def customer_dashboard(request):
    if request.user.role != 'Customer':
        return redirect('dashboard')
        
    customer = request.user.customer_profile
    requests = customer.requests.all().order_by('-created_at')
    
    context = {
        'requests': requests,
    }
    return render(request, 'dashboard/customer_dashboard.html', context)
