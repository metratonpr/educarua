from rest_framework import serializers
from .models import Autor, Categoria, Noticia, Comentario, Galeria, Oficina, Depoimento


class AutorSerializer(serializers.ModelSerializer):
    total_noticias = serializers.SerializerMethodField()
    
    class Meta:
        model = Autor
        fields = [
            'id', 'nome', 'email', 'bio', 'foto',
            'ativo', 'total_noticias', 'criado_em'
        ]
        read_only_fields = ['criado_em']
    
    def get_total_noticias(self, obj):
        return obj.noticias.filter(publicado=True).count()


class CategoriaSerializer(serializers.ModelSerializer):
    total_noticias = serializers.SerializerMethodField()
    
    class Meta:
        model = Categoria
        fields = [
            'id', 'nome', 'slug', 'descricao', 'cor',
            'ativa', 'total_noticias', 'criado_em'
        ]
        read_only_fields = ['slug', 'criado_em']
    
    def get_total_noticias(self, obj):
        return obj.noticias.filter(publicado=True).count()


class ComentarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comentario
        fields = [
            'id', 'noticia', 'nome', 'email', 'comentario',
            'aprovado', 'criado_em'
        ]
        read_only_fields = ['criado_em', 'aprovado', 'noticia']
        extra_kwargs = {
            'email': {'write_only': True}  # Não expor email publicamente
        }
    
    def create(self, validated_data):
        # Capturar IP do request
        request = self.context.get('request')
        if request:
            x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
            if x_forwarded_for:
                ip = x_forwarded_for.split(',')[0]
            else:
                ip = request.META.get('REMOTE_ADDR')
            validated_data['ip_address'] = ip
        
        return super().create(validated_data)


class NoticiaListSerializer(serializers.ModelSerializer):
    """Serializer para listagem de notícias (menos detalhes)"""
    autor = AutorSerializer(read_only=True)
    categorias = CategoriaSerializer(many=True, read_only=True)
    total_comentarios = serializers.SerializerMethodField()
    imagem_url = serializers.SerializerMethodField()
    
    class Meta:
        model = Noticia
        fields = [
            'id', 'titulo', 'slug', 'subtitulo', 'resumo',
            'imagem_destaque', 'imagem_url', 'imagem_alt',
            'autor', 'categorias', 'publicado', 'destaque',
            'data_publicacao', 'visualizacoes', 'total_comentarios'
        ]
    
    def get_total_comentarios(self, obj):
        return obj.comentarios.filter(aprovado=True).count()
    
    def get_imagem_url(self, obj):
        if obj.imagem_destaque:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.imagem_destaque.url)
        return None


class NoticiaDetailSerializer(serializers.ModelSerializer):
    """Serializer para detalhes completos da notícia"""
    autor = AutorSerializer(read_only=True)
    categorias = CategoriaSerializer(many=True, read_only=True)
    comentarios_aprovados = serializers.SerializerMethodField()
    total_comentarios = serializers.SerializerMethodField()
    imagem_url = serializers.SerializerMethodField()
    
    class Meta:
        model = Noticia
        fields = [
            'id', 'titulo', 'slug', 'subtitulo', 'conteudo', 'resumo',
            'imagem_destaque', 'imagem_url', 'imagem_alt',
            'autor', 'categorias', 'publicado', 'destaque',
            'data_publicacao', 'criado_em', 'atualizado_em',
            'visualizacoes', 'total_comentarios', 'comentarios_aprovados',
            'meta_description', 'meta_keywords'
        ]
    
    def get_total_comentarios(self, obj):
        return obj.comentarios.filter(aprovado=True).count()
    
    def get_comentarios_aprovados(self, obj):
        comentarios = obj.comentarios.filter(aprovado=True).order_by('-criado_em')
        return ComentarioSerializer(comentarios, many=True).data
    
    def get_imagem_url(self, obj):
        if obj.imagem_destaque:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.imagem_destaque.url)
        return None


class NoticiaCreateUpdateSerializer(serializers.ModelSerializer):
    """Serializer para criar/editar notícias (admin)"""
    class Meta:
        model = Noticia
        fields = [
            'titulo', 'slug', 'subtitulo', 'conteudo', 'resumo',
            'imagem_destaque', 'imagem_alt', 'autor', 'categorias',
            'publicado', 'destaque', 'data_publicacao',
            'meta_description', 'meta_keywords'
        ]
        read_only_fields = ['slug']


class GaleriaSerializer(serializers.ModelSerializer):
    imagem_url = serializers.SerializerMethodField()
    
    class Meta:
        model = Galeria
        fields = [
            'id', 'titulo', 'slug', 'artista', 'local',
            'imagem', 'imagem_url', 'imagem_alt',
            'descricao_antes', 'descricao_depois', 'citacao',
            'ativo', 'ordem', 'data_criacao', 'criado_em'
        ]
        read_only_fields = ['slug', 'criado_em']
    
    def get_imagem_url(self, obj):
        if obj.imagem:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.imagem.url)
        return None


class OficinaSerializer(serializers.ModelSerializer):
    vagas_disponiveis = serializers.SerializerMethodField()
    esta_lotada = serializers.SerializerMethodField()
    
    class Meta:
        model = Oficina
        fields = [
            'id', 'titulo', 'slug', 'descricao',
            'data_hora', 'duracao_horas', 'local', 'publico_alvo',
            'vagas_total', 'vagas_ocupadas', 'vagas_disponiveis',
            'esta_lotada', 'ativa', 'inscricoes_abertas',
            'criado_em'
        ]
        read_only_fields = ['slug', 'criado_em', 'vagas_ocupadas']
    
    def get_vagas_disponiveis(self, obj):
        return obj.vagas_disponiveis()
    
    def get_esta_lotada(self, obj):
        return obj.esta_lotada()


class DepoimentoSerializer(serializers.ModelSerializer):
    foto_url = serializers.SerializerMethodField()
    tipo_display = serializers.CharField(source='get_tipo_display', read_only=True)
    nome_completo = serializers.SerializerMethodField()
    
    class Meta:
        model = Depoimento
        fields = [
            'id', 'nome', 'tipo', 'tipo_display', 'complemento',
            'nome_completo', 'depoimento', 'foto', 'foto_url',
            'aprovado', 'destaque', 'ordem', 'criado_em'
        ]
        read_only_fields = ['criado_em', 'aprovado']
    
    def get_foto_url(self, obj):
        if obj.foto:
            request = self.context.get('request')
            if request:
                return request.build_absolute_uri(obj.foto.url)
        return None
    
    def get_nome_completo(self, obj):
        if obj.complemento:
            return f"{obj.nome}, {obj.complemento}"
        return obj.nome

