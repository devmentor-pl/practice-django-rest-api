from rest_framework.decorators import api_view
from rest_framework.response import Response

# Create your views here.
@api_view(['POST'])
def rate_movie_view(request):
    movie = request.data.get('movie')
    rating = request.data.get('rating')
    if not movie:
        return Response({'error': "Pole 'movie' nie może być puste"}, status=400)
    elif not rating:
        return Response({'error': "Pole 'rating' nie może być puste"}, status=400)
    elif not isinstance(rating, int):
        return Response({'error': "Ocena musi być liczbą całkowitą od 1 do 10"}, status=400)
    elif rating < 1 or rating > 10:
        return Response({'error': "Ocena musi być liczbą całkowitą od 1 do 10"}, status=400)
    else:
        message = f'Oceniono film {movie} na {rating}/10'
        return Response({'message': message}, status=201)
