from django.http.response import HttpResponseForbidden
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login

from .models import Ticket, Comment
from .forms import TicketForm, CommentForm, RegisterForm


@login_required
def ticket_list(request):
    query = request.GET.get('q', '')
    status_filter= request.GET.get('status', '')
    if request.user.profile.is_agent or request.user.is_superuser:
        tickets = Ticket.objects.all()
    else:
        tickets = Ticket.objects.filter(created_by=request.user)

    if query:
        tickets = tickets.filter(title__icontains=query)

    if status_filter:
        tickets = tickets.filter(status=status_filter)

    tickets = tickets.order_by('-created_at')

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


@login_required
def ticket_detail(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)

    is_agent = getattr(request.user.profile, 'is_agent', False) if hasattr(request.user, 'profile') else False

    if not is_agent and ticket.created_by != request.user:
        return redirect('ticket_list')

    comments = ticket.comments.all().order_by('created_at')
    form = CommentForm()

    context = {
        'ticket' : ticket,
        'comments' : comments,
        'form' : form,
    }
    return render(request, 'core/ticket_detail.html', context)


@login_required
def add_comment(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    if request.method == 'POST':
        form = CommentForm(request.POST, request.FILES)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.ticket = ticket
            comment.author = request.user
            comment.save()

    return redirect('ticket_detail', ticket_id=ticket.id)


@login_required
def take_ticket(request, ticket_id):
    ticket =get_object_or_404(Ticket, id=ticket_id)
    is_agent = getattr(request.user.profile, 'is_agent', False) if hasattr(request.user, 'profile') else False

    if not is_agent:
        return HttpResponseForbidden("У вас нет прав для этого действия")

    if request.method == 'POST':
        ticket.assigned_to = request.user
        ticket.status = 'IN_PROGRESS'
        ticket.save()
    return redirect('ticket_detail', ticket_id=ticket.id)

@login_required
def close_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    is_agent = getattr(request.user.profile, 'is_agent', False) if hasattr(request.user, 'profile') else False

    if not is_agent:
        return HttpResponseForbidden("У вас нет прав для этого действия")

    if request.method == 'POST':
        ticket.status = 'CLOSED'
        ticket.save()

    return redirect('ticket_detail', ticket_id=ticket.id)


@login_required
def dashboard(request):
    total = Ticket.objects.all().count()
    new_count = Ticket.objects.filter(status='NEW').count()
    in_progress_count = Ticket.objects.filter(status='IN_PROGRESS').count()
    closed_count = Ticket.objects.filter(status='CLOSED').count()

    context = {
        'total' : total,
        'new' : new_count,
        'in_progress' : in_progress_count,
        'closed' : closed_count
    }
    return render(request, 'core/dashboard.html', context)


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            redirect('ticket_list')

    if request.method == "GET":
        form = RegisterForm()

    return render(request, 'core/register.html', {'form': form})
