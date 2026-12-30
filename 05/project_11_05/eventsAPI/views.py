from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.utils import timezone
from datetime import timedelta
from .models import Event
from .serializers import EventSerializer

class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer

    @action(detail=False, methods=['get'])
    def recent(self, request):
        today = timezone.localdate()
        start_date = today - timedelta(days=6)
        recent_events = Event.objects.filter(date__gte=start_date, date__lte=today)
        recent_events_serialized = EventSerializer(recent_events, many=True)
        
        return Response(recent_events_serialized.data)