from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.views import APIView

# Create your views here.
ideas = []
id = 1

class IdeaAPIView(APIView):
    def get(self, request):
        return Response(ideas)
    def post(self, request):
        global id
        description = request.data.get('description')
        if not description:
            return Response({'error': 'Należy podać opis idei'})
        else:
            idea = {"id": id, "description": description}
            ideas.append(idea)
            id += 1
            return Response(idea, status=201)
