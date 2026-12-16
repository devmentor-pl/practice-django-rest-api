from rest_framework.decorators import api_view
from rest_framework.response import Response

lang_map = {
    'ne': 'Hej!', 'pl': 'Cześć!', 'en': 'Hello!', 'fr': 'Salut!',
    'it': 'Ciao!', 'es': 'Hola!', 'ua': 'Pryvit!'
}

# Create your views here.
@api_view(['GET'])
def hello_view(request):
    lang = request.query_params.get('lang', 'ne')
    message = lang_map[lang]
    return Response({'message': message})