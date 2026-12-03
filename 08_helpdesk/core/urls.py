from django.urls import path, include
from . import views

urlpatterns = [
    path('', views.ticket_list, name = 'ticket_list'),
    path('ticket/create/', views.ticket_create, name='ticket_create'),
    path('ticket/<int:ticket_id>/', views.ticket_detail, name='ticket_detail'),
    path('ticket/<int:ticket_id>/comment/', views.add_comment, name='add_comment'),
    path('ticket/<int:ticket_id>/take/', views.take_ticket, name = 'take_ticket'),
    path('ticket/<int:ticket_id>/close/', views.close_ticket, name='close_ticket'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('register/', views.register, name= 'register')
]