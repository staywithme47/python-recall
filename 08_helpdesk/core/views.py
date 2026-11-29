from django.db.models import Model
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Ticket
from .forms import TicketForm

@login_required
def ticket_list(request):
    if request.user.profile.is_agent or request.user.is_superuser:
        tickets = Ticket.objects.all().order_by('-created_at')

    else:
        tickets = Ticket.objects.filter(created_by=request.user).order_by('-created_at')

    return render(request, 'core/ticket_list.html', {'tickets':tickets})


@login_required
def ticket_create(request):
    if request.method == 'POST':
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.created_by = request.user
            ticket.save()
            return redirect('ticket_list')

    else:
        form = TicketForm()

    context = {
        'form':form
        }

    return render(request, 'core/ticket_form.html', context)

