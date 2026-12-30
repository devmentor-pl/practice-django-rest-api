from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view

lang_map = {
    'na': 'Hej!', 'pl': 'Cześć!', 'en': 'Hello!', 'de': 'Hallo!',
    'fr': 'Salut!', 'it': 'Ciao!', 'es': 'Hola!', 'ua': 'Pryvit!'    
}

@api_view(['GET'])
def hello_view(request):
    language = request.query_params.get('lang', 'na')
    if language not in lang_map:
        return Response({'message': 'Language not supported'})
    message = lang_map[language]
    return Response({'message': message})
