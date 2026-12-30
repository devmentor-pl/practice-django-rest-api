from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import IdeaAPISerializer

ideas: list[dict] = []
next_id = 1

class IdeaAPIView(APIView):
    def get(self, request):
        return Response(ideas)
    
    def post(self, request):
        global next_id
 
        idea_serialized = IdeaAPISerializer(data=request.data)
        idea_serialized.is_valid(raise_exception=True)
        idea = {
            "id": next_id,
            "description": idea_serialized.validated_data['description']
        }

        ideas.append(idea)
        next_id += 1

        return Response(f'Dodano pomysł: {idea['description']}')
