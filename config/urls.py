"""
URL configuration for Grafite que Transforma project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from blog.views import (
    HomeView,
    NoticiasPageView,
    NoticiaDetailPageView,
    InscricaoCreateView,
    OficinasPageView,
)

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('noticias/', NoticiasPageView.as_view(), name='noticias'),
    path('noticia/<slug:slug>/', NoticiaDetailPageView.as_view(), name='noticia_detalhe'),
    path('oficinas/', OficinasPageView.as_view(), name='oficinas'),
    path('inscricoes/enviar/', InscricaoCreateView.as_view(), name='inscricao'),
    path('admin/', admin.site.urls),
    path('api/', include('blog.urls')),
    path('ckeditor/', include('ckeditor_uploader.urls')),
]

# Configuração para servir arquivos de mídia em desenvolvimento
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Customização do Admin
admin.site.site_header = "Grafite que Transforma - Administração"
admin.site.site_title = "Admin Grafite"
admin.site.index_title = "Painel de Controle"
