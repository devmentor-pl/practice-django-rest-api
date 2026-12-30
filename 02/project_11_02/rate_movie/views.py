from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError

def rate_movie_valid(movie, rating):
    if not movie:
        raise ValidationError({"error": "Pole 'movie' nie może być puste"})
    elif rating is None or rating == "":
        raise ValidationError({"error": "Pole 'rating' nie może być puste"})
    elif not isinstance(rating, int):
        raise ValidationError({"error": "Ocena musi być liczbą całkowitą od 1 do 10"})
    elif rating < 1 or rating > 10:
        raise ValidationError({"error": "Ocena musi być liczbą całkowitą od 1 do 10"})

@api_view(['POST'])
def rate_movie_view(request):
    movie = request.data.get('movie')
    rating = request.data.get('rating')

    rate_movie_valid(movie, rating)

    message = f"Oceniono film '{movie}' na {rating}/10"
    return Response({'message': message}, status=201)
