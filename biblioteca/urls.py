from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import RegistroView, LibroViewSet, BuscarGoogleBooksView, index_view

router = DefaultRouter()
router.register(r'libros', LibroViewSet, basename='libros')

urlpatterns = [
    path('', index_view, name='home'),
    path('api/registro/', RegistroView.as_view(), name='api_registro'),
    path('api/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/externo/google-books/', BuscarGoogleBooksView.as_view(), name='google_books'),
    path('api/', include(router.urls)),
]