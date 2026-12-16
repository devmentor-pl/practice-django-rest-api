from rest_framework import serializers
from .models import Recipe, Ingredient

class IngredientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ingredient
        fields = '__all__' 

class RecipeSerializer(serializers.ModelSerializer):
    ingredients = serializers.ListField(child=serializers.CharField(max_length=100),write_only=True)
    class Meta:
        model = Recipe
        fields = ['id', 'title', 'ingredients']

    def create(self, validated_data):
        recipe = Recipe.objects.create(title=validated_data['title'])

        for name in validated_data['ingredients']:
            Ingredient.objects.create(name=name, recipe=recipe)

        return recipe

    def to_representation(self, instance):
        return {
            'id': instance.id,
            'title': instance.title,
            'ingredients': [
                ingredient.name
                for ingredient in instance.ingredient_set.all()
            ]
        }

# Przy serializerze już połowę kodu mi chatgpt napisał. Nie wiedziałem jak uwzględnić zagnieżdżenie danych.



