from django.shortcuts import render
from rest_framework.views import APIView
from .models import Recipe, Ingredient
from rest_framework.response import Response
from .serializers import RecipeSerializer

class RecipeAPIView(APIView):
    def get(self, request):
        recipes = Recipe.objects.all()
        recipes_serialized = RecipeSerializer(recipes, many=True)
        return Response(recipes_serialized.data)

    def post(self, request):
        title = request.data.get('title')
        ingredients = request.data.get('ingredients')

        recipe = Recipe.objects.create(title=title)
        for i in ingredients:
            Ingredient.objects.create(name=i, recipe=recipe)
        
        return Response(f'Dodano przepis: {title}')
