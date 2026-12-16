from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Event
from .serializers import EventSerializer
from django.utils import timezone
from datetime import timedelta


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all()
    serializer_class = EventSerializer

    @action(detail=False, methods=['Get'])
    def recent(self, request):
        today = timezone.localdate()
        end_date = today + timedelta(days=7)
        events = Event.objects.filter(date__gte=today, date__lte=end_date)

        serializer = EventSerializer(events, many=True)

        return Response(serializer.data)



