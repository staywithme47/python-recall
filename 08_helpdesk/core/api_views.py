from rest_framework import viewsets
from .models import Ticket, Comment
from .serializers import TicketSerializer, CommentSerializer


class TicketViewSet(viewsets.ModelViewSet):
    queryset = Ticket.objects.all().order_by('-created_at')
    serializer_class = TicketSerializer

    def get_queryset(self):
        user = self.request.user
        is_agent = getattr(user.profile, 'is_agent', False) if hasattr(user, 'profile') else False

        if is_agent or user.is_superuser:
            return Ticket.objects.all().order_by('-created_at')

        return Ticket.objects.filter(created_by=user).order_by('-created_at')


    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)



class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer

    def perform_create(self,serializer):
        serializer.save(author=self.request.user)