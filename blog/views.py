import json

from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.views import View
from django.views.generic import TemplateView
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, status, viewsets
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly
from rest_framework.response import Response

from .models import Autor, Categoria, Comentario, Depoimento, Galeria, Inscricao, Noticia, Oficina
from .serializers import (
    AutorSerializer,
    CategoriaSerializer,
    ComentarioSerializer,
    DepoimentoSerializer,
    GaleriaSerializer,
    NoticiaCreateUpdateSerializer,
    NoticiaDetailSerializer,
    NoticiaListSerializer,
    OficinaSerializer,
)


class AutorViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet para listar autores ativos
    GET /api/autores/ - Lista todos os autores ativos
    GET /api/autores/{id}/ - Detalhes de um autor
    """
    queryset = Autor.objects.filter(ativo=True)
    serializer_class = AutorSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nome', 'bio']
    ordering_fields = ['nome', 'criado_em']
    ordering = ['nome']


class CategoriaViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet para listar categorias ativas
    GET /api/categorias/ - Lista todas as categorias ativas
    GET /api/categorias/{slug}/ - Detalhes de uma categoria
    """
    queryset = Categoria.objects.filter(ativa=True)
    serializer_class = CategoriaSerializer
    lookup_field = 'slug'
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['nome', 'descricao']
    ordering_fields = ['nome', 'criado_em']
    ordering = ['nome']


class NoticiaViewSet(viewsets.ModelViewSet):
    """
    ViewSet completo para notícias
    GET /api/noticias/ - Lista notícias publicadas
    GET /api/noticias/{slug}/ - Detalhes de uma notícia
    GET /api/noticias/destaques/ - Notícias em destaque
    GET /api/noticias/recentes/ - Notícias mais recentes
    POST /api/noticias/{slug}/comentar/ - Adicionar comentário
    """
    queryset = Noticia.objects.filter(publicado=True)
    lookup_field = 'slug'
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['categorias__slug', 'autor__id', 'destaque']
    search_fields = ['titulo', 'subtitulo', 'conteudo', 'resumo']
    ordering_fields = ['data_publicacao', 'visualizacoes', 'criado_em']
    ordering = ['-data_publicacao']
    
    def get_serializer_class(self):
        if self.action == 'retrieve':
            return NoticiaDetailSerializer
        elif self.action in ['create', 'update', 'partial_update']:
            return NoticiaCreateUpdateSerializer
        return NoticiaListSerializer
    
    def retrieve(self, request, *args, **kwargs):
        """Incrementa visualizações ao visualizar detalhes"""
        instance = self.get_object()
        instance.incrementar_visualizacoes()
        serializer = self.get_serializer(instance)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def destaques(self, request):
        """Retorna notícias em destaque"""
        noticias = self.get_queryset().filter(destaque=True)[:6]
        serializer = self.get_serializer(noticias, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def recentes(self, request):
        """Retorna as 10 notícias mais recentes"""
        noticias = self.get_queryset().order_by('-data_publicacao')[:10]
        serializer = self.get_serializer(noticias, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'], permission_classes=[AllowAny])
    def comentar(self, request, slug=None):
        """Adiciona um comentário a uma notícia"""
        noticia = self.get_object()
        serializer = ComentarioSerializer(
            data=request.data,
            context={'request': request}
        )
        
        if serializer.is_valid():
            serializer.save(noticia=noticia)
            return Response(
                {
                    'message': 'Comentário enviado com sucesso! Aguarde aprovação.',
                    'comentario': serializer.data
                },
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['get'])
    def comentarios(self, request, slug=None):
        """Lista comentários aprovados de uma notícia"""
        noticia = self.get_object()
        comentarios = noticia.comentarios.filter(aprovado=True).order_by('-criado_em')
        serializer = ComentarioSerializer(comentarios, many=True)
        return Response(serializer.data)


class ComentarioViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet somente leitura para comentários aprovados
    GET /api/comentarios/ - Lista todos os comentários aprovados
    GET /api/comentarios/{id}/ - Detalhes de um comentário
    """
    queryset = Comentario.objects.filter(aprovado=True)
    serializer_class = ComentarioSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['noticia__slug']
    ordering_fields = ['criado_em']
    ordering = ['-criado_em']


class GaleriaViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet para obras da galeria
    GET /api/galeria/ - Lista todas as obras ativas
    GET /api/galeria/{slug}/ - Detalhes de uma obra
    """
    queryset = Galeria.objects.filter(ativo=True)
    serializer_class = GaleriaSerializer
    lookup_field = 'slug'
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['titulo', 'artista', 'local', 'descricao_antes', 'descricao_depois']
    ordering_fields = ['ordem', 'data_criacao', 'criado_em']
    ordering = ['ordem', '-data_criacao']


class OficinaViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet para oficinas e atividades
    GET /api/oficinas/ - Lista oficinas ativas
    GET /api/oficinas/{slug}/ - Detalhes de uma oficina
    GET /api/oficinas/proximas/ - Próximas oficinas (futuras)
    GET /api/oficinas/disponiveis/ - Oficinas com vagas disponíveis
    """
    queryset = Oficina.objects.filter(ativa=True)
    serializer_class = OficinaSerializer
    lookup_field = 'slug'
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['inscricoes_abertas']
    search_fields = ['titulo', 'descricao', 'local', 'publico_alvo']
    ordering_fields = ['data_hora', 'criado_em']
    ordering = ['data_hora']
    
    @action(detail=False, methods=['get'])
    def proximas(self, request):
        """Retorna oficinas futuras"""
        agora = timezone.now()
        oficinas = self.get_queryset().filter(data_hora__gte=agora).order_by('data_hora')[:10]
        serializer = self.get_serializer(oficinas, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def disponiveis(self, request):
        """Retorna oficinas com vagas disponíveis e inscrições abertas"""
        agora = timezone.now()
        oficinas = self.get_queryset().filter(
            inscricoes_abertas=True,
            data_hora__gte=agora
        ).order_by('data_hora')
        
        # Filtrar apenas as que têm vagas
        oficinas_com_vagas = [o for o in oficinas if o.vagas_disponiveis() > 0]
        serializer = self.get_serializer(oficinas_com_vagas, many=True)
        return Response(serializer.data)


class DepoimentoViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet para depoimentos
    GET /api/depoimentos/ - Lista depoimentos aprovados
    GET /api/depoimentos/{id}/ - Detalhes de um depoimento
    GET /api/depoimentos/destaques/ - Depoimentos em destaque
    """
    queryset = Depoimento.objects.filter(aprovado=True)
    serializer_class = DepoimentoSerializer
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['tipo', 'destaque']
    ordering_fields = ['ordem', 'criado_em']
    ordering = ['-destaque', 'ordem', '-criado_em']
    
    @action(detail=False, methods=['get'])
    def destaques(self, request):
        """Retorna depoimentos em destaque"""
        depoimentos = self.get_queryset().filter(destaque=True)[:6]
        serializer = self.get_serializer(depoimentos, many=True)
        return Response(serializer.data)


class HomeView(TemplateView):
    """Landing page servida diretamente pelo backend"""
    template_name = 'index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['noticias'] = (
            Noticia.objects.filter(publicado=True)
            .select_related('autor')
            .prefetch_related('categorias')
            .order_by('-destaque', '-data_publicacao', '-criado_em')[:3]
        )

        context['galeria'] = (
            Galeria.objects.filter(ativo=True)
            .order_by('ordem', '-data_criacao', '-criado_em')[:6]
        )

        agora = timezone.now()
        context['oficinas'] = (
            Oficina.objects.filter(ativa=True, data_hora__gte=agora)
            .order_by('data_hora')[:6]
        )

        context['depoimentos'] = (
            Depoimento.objects.filter(aprovado=True)
            .order_by('-destaque', 'ordem', '-criado_em')[:6]
        )

        context['stats'] = [
            {
                'label': 'Autores engajados',
                'value': Autor.objects.filter(ativo=True).count(),
            },
            {
                'label': 'Notícias publicadas',
                'value': Noticia.objects.filter(publicado=True).count(),
            },
            {
                'label': 'Oficinas ativas',
                'value': Oficina.objects.filter(ativa=True).count(),
            },
            {
                'label': 'Histórias reais',
                'value': Depoimento.objects.filter(aprovado=True).count(),
            },
        ]

        return context


class NoticiasPageView(TemplateView):
    """Página dedicada para listar notícias com filtros por categoria."""
    template_name = 'noticias/lista.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        categoria_slug = self.request.GET.get('categoria')

        noticias = (
            Noticia.objects.filter(publicado=True)
            .select_related('autor')
            .prefetch_related('categorias')
            .order_by('-data_publicacao', '-criado_em')
        )
        if categoria_slug:
            noticias = noticias.filter(categorias__slug=categoria_slug)

        context['noticias'] = noticias
        context['categorias'] = Categoria.objects.filter(ativa=True)
        context['categoria_selecionada'] = categoria_slug
        return context


class NoticiaDetailPageView(TemplateView):
    """Página para leitura de uma notícia específica."""
    template_name = 'noticias/detalhe.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        noticia = self._get_noticia()
        noticia.incrementar_visualizacoes()
        context['noticia'] = noticia
        context['categorias'] = noticia.categorias.all()
        context['comentarios'] = noticia.comentarios.filter(aprovado=True).order_by('-criado_em')
        context['mais_noticias'] = (
            Noticia.objects.filter(publicado=True)
            .exclude(id=noticia.id)
            .order_by('-data_publicacao', '-criado_em')[:3]
        )
        return context

    def _get_noticia(self):
        queryset = (
            Noticia.objects.filter(publicado=True)
            .select_related('autor')
            .prefetch_related('categorias', 'comentarios')
        )
        return get_object_or_404(queryset, slug=self.kwargs.get('slug'))


class InscricaoCreateView(View):
    """Recebe inscrições enviadas pelo formulário do site."""

    def post(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body.decode('utf-8'))
        except json.JSONDecodeError:
            data = request.POST

        nome = (data.get('nome') or '').strip()
        email = (data.get('email') or '').strip()
        telefone = (data.get('telefone') or '').strip()
        tipo = (data.get('participacao') or data.get('tipo') or '').strip()
        mensagem = (data.get('mensagem') or '').strip()

        if not all([nome, email, telefone, tipo, mensagem]):
            return JsonResponse(
                {'error': 'Por favor, preencha todos os campos.'},
                status=400
            )

        inscricao = Inscricao.objects.create(
            nome=nome,
            email=email,
            telefone=telefone,
            tipo=tipo,
            mensagem=mensagem,
            origem=data.get('origem', 'site'),
        )

        return JsonResponse(
            {
                'message': 'Inscrição enviada com sucesso! Nossa equipe retornará em breve.',
                'id': inscricao.id,
            },
            status=201,
        )


class OficinasPageView(TemplateView):
    """Página com as oficinas futuras e formulário dedicado de inscrição."""
    template_name = 'oficinas/lista.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        agora = timezone.now()
        oficinas = (
            Oficina.objects.filter(ativa=True, data_hora__gte=agora)
            .order_by('data_hora')
        )
        context['oficinas'] = oficinas
        return context

