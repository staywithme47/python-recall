from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import TicketViewSet, CommentViewSet
from .urls import urlpatterns


router = DefaultRouter()
router.register(r'tickets', TicketViewSet)
router.register(r'comments', CommentViewSet)

urlpatterns = [
    path('', include(router.urls)),
]