from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.ticket_list, name = 'ticket_list'),
    path('ticket/create/', views.ticket_create, name='ticket_create'),

]