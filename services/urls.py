from django.urls import path
from . import views

urlpatterns = [
    path('', views.request_list, name='request_list'),
    path('new/', views.request_create, name='request_create'),
    path('<int:pk>/assign/', views.request_assign, name='request_assign'),
    path('<int:pk>/update/', views.request_update, name='request_update'),
]
