import csv
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.mail import send_mail
from django.http import HttpResponse
from .models import ServiceRequest, ServiceAssignment
from .forms import ServiceRequestForm, ServiceAssignmentForm, ServiceStatusUpdateForm
from django.db.models import Q

def is_customer(user):
    return user.is_authenticated and user.role == 'Customer'

def is_admin(user):
    return user.is_authenticated and user.role == 'Admin'

def is_technician(user):
    return user.is_authenticated and user.role == 'Technician'

@login_required
def request_list(request):
    if request.user.role != 'Admin':
        return redirect('dashboard')
        
    requests = ServiceRequest.objects.all().order_by('-created_at')
    
    # Search and Filter logic
    query = request.GET.get('q')
    status_filter = request.GET.get('status')
    export = request.GET.get('export')
    
    if query:
        requests = requests.filter(
            Q(customer__user__first_name__icontains=query) |
            Q(customer__user__last_name__icontains=query) |
            Q(customer__phone__icontains=query) |
            Q(service_type__icontains=query)
        )
    
    if status_filter:
        requests = requests.filter(status=status_filter)
        
    # Export to CSV feature
    if export == 'csv':
        response = HttpResponse(content_type='text/csv')
        response['Content-Disposition'] = 'attachment; filename="service_requests.csv"'
        
        writer = csv.writer(response)
        writer.writerow(['ID', 'Customer', 'Phone', 'Service Type', 'Priority', 'Status', 'Created At'])
        
        for req in requests:
            writer.writerow([
                req.id, 
                req.customer.user.get_full_name(), 
                req.customer.phone,
                req.service_type,
                req.priority,
                req.status,
                req.created_at.strftime("%Y-%m-%d %H:%M")
            ])
        return response

    return render(request, 'services/request_list.html', {'requests': requests, 'status_filter': status_filter, 'query': query})

@user_passes_test(is_customer)
def request_create(request):
    if request.method == 'POST':
        form = ServiceRequestForm(request.POST, request.FILES)
        if form.is_valid():
            service_request = form.save(commit=False)
            service_request.customer = request.user.customer_profile
            service_request.save()
            return redirect('dashboard')
    else:
        form = ServiceRequestForm()
    return render(request, 'services/request_form.html', {'form': form, 'title': 'Create Service Request'})

@user_passes_test(is_admin)
def request_assign(request, pk):
    service_request = get_object_or_404(ServiceRequest, pk=pk)
    
    if request.method == 'POST':
        form = ServiceAssignmentForm(request.POST)
        if form.is_valid():
            # Create assignment
            assignment = form.save(commit=False)
            assignment.service_request = service_request
            assignment.save()
            
            # Update request status
            service_request.status = 'Assigned'
            service_request.save()
            
            # Email Notification
            tech_email = assignment.technician.user.email
            if tech_email:
                send_mail(
                    'New Service Assignment',
                    f'You have been assigned to an {service_request.priority} priority {service_request.service_type} request.',
                    'admin@smartservice.com',
                    [tech_email],
                    fail_silently=True,
                )
                
            return redirect('request_list')
    else:
        form = ServiceAssignmentForm()
    
    return render(request, 'services/request_assign.html', {'form': form, 'request_obj': service_request})

@login_required
def request_update(request, pk):
    service_request = get_object_or_404(ServiceRequest, pk=pk)
    
    # Only assigned tech can update
    if request.user.role != 'Technician' or not hasattr(service_request, 'assignment') or service_request.assignment.technician.user != request.user:
        return redirect('dashboard')
        
    if request.method == 'POST':
        form = ServiceStatusUpdateForm(request.POST, instance=service_request)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = ServiceStatusUpdateForm(instance=service_request)
        
    return render(request, 'services/request_update.html', {'form': form, 'request_obj': service_request})
