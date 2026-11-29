from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Ticket

@login_required
def ticket_list(request):
    if request.user.profile.is_agent or request.user.is_superuser:
        tickets = Ticket.objects.all().order_by('-created_at')

    else:
        tickets = Ticket.objects.filter(created_by=request.user).order_by('-created_at')

    return render(request, 'core/ticket_list.html', {'tickets':tickets})


