from rest_framework import serializers
from .models import Ticket, Comment


class TicketSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ticket
        fields = '__all__'
        read_only_fields = ['created_by', 'created_at']

class CommentSerializer(serializers.ModelSerializer):
    model = Comment
    fields = '__all__'
    read_only_fields = ['author', 'created_at']

