from django.urls import path
from . import views

urlpatterns = [
    path('', views.technician_list, name='technician_list'),
    path('add/', views.technician_create, name='technician_create'),
    path('<int:pk>/delete/', views.technician_delete, name='technician_delete'),
]
