from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    AutorViewSet, CategoriaViewSet, NoticiaViewSet, ComentarioViewSet,
    GaleriaViewSet, OficinaViewSet, DepoimentoViewSet
)

router = DefaultRouter()
router.register(r'autores', AutorViewSet, basename='autor')
router.register(r'categorias', CategoriaViewSet, basename='categoria')
router.register(r'noticias', NoticiaViewSet, basename='noticia')
router.register(r'comentarios', ComentarioViewSet, basename='comentario')
router.register(r'galeria', GaleriaViewSet, basename='galeria')
router.register(r'oficinas', OficinaViewSet, basename='oficina')
router.register(r'depoimentos', DepoimentoViewSet, basename='depoimento')

urlpatterns = [
    path('', include(router.urls)),
]
