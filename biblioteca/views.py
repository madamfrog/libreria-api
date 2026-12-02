import requests
from django.shortcuts import render
from rest_framework import viewsets, generics, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser
from guardian.shortcuts import assign_perm

from .models import Usuario, Libro
from .serializers import RegistroUsuarioSerializer, LibroSerializer
from .permissions import EsPropietarioObjetoGuardian

# Vista Frontend
def index_view(request):
    return render(request, 'index.html')

# Endpoint de Registro de Usuario
class RegistroView(generics.CreateAPIView):
    queryset = Usuario.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = RegistroUsuarioSerializer

# API REST de Libros con Django Guardian
class LibroViewSet(viewsets.ModelViewSet):
    queryset = Libro.objects.all().order_by('-fecha_subida')
    serializer_class = LibroSerializer
    parser_classes = [MultiPartParser, FormParser]
    permission_classes = [permissions.IsAuthenticated, EsPropietarioObjetoGuardian]

    def perform_create(self, serializer):
        libro = serializer.save(subido_por=self.request.user)
        # Asignar permisos a nivel de objeto con Django Guardian
        assign_perm('change_libro', self.request.user, libro)
        assign_perm('delete_libro', self.request.user, libro)

# Integración Externa: Consulta a Google Books API
class BuscarGoogleBooksView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        query = request.query_params.get('q', '')
        if not query:
            return Response({"error": "Debe enviar el parámetro ?q=titulo"}, status=status.HTTP_400_BAD_REQUEST)
        
        url = f"https://www.googleapis.com/books/v1/volumes?q={query}&maxResults=3"
        try:
            res = requests.get(url, timeout=5)
            data = res.json()
            resultados = []
            for item in data.get('items', []):
                info = item.get('volumeInfo', {})
                resultados.append({
                    'titulo': info.get('title', 'Sin título'),
                    'autor': ', '.join(info.get('authors', ['Autor desconocido'])),
                    'descripcion': info.get('description', '')[:300]
                })
            return Response(resultados, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"error": "Error al conectar con Google Books API"}, status=status.HTTP_502_BAD_GATEWAY)