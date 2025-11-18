from django.db import models
from django.utils.text import slugify
from django.core.validators import EmailValidator
from ckeditor_uploader.fields import RichTextUploadingField


class Autor(models.Model):
    """Modelo para autores das notícias"""
    nome = models.CharField(max_length=200, verbose_name="Nome Completo")
    email = models.EmailField(unique=True, validators=[EmailValidator()])
    bio = models.TextField(verbose_name="Biografia", blank=True)
    foto = models.ImageField(
        upload_to='autores/',
        blank=True,
        null=True,
        verbose_name="Foto do Autor"
    )
    ativo = models.BooleanField(default=True, verbose_name="Ativo")
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Autor"
        verbose_name_plural = "Autores"
        ordering = ['nome']

    def __str__(self):
        return self.nome


class Categoria(models.Model):
    """Modelo para categorias das notícias"""
    nome = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    descricao = models.TextField(blank=True, verbose_name="Descrição")
    cor = models.CharField(
        max_length=7,
        default="#8A2BE2",
        help_text="Código hexadecimal da cor (ex: #8A2BE2)",
        verbose_name="Cor"
    )
    ativa = models.BooleanField(default=True, verbose_name="Ativa")
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"
        ordering = ['nome']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nome)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.nome


class Noticia(models.Model):
    """Modelo principal para notícias/posts do blog"""
    titulo = models.CharField(max_length=250, verbose_name="Título")
    slug = models.SlugField(max_length=250, unique=True, blank=True)
    subtitulo = models.CharField(
        max_length=300,
        blank=True,
        verbose_name="Subtítulo"
    )
    
    # Conteúdo
    conteudo = RichTextUploadingField(verbose_name="Conteúdo")
    resumo = models.TextField(
        max_length=500,
        help_text="Resumo da notícia (até 500 caracteres)",
        verbose_name="Resumo"
    )
    
    # Imagem destaque
    imagem_destaque = models.ImageField(
        upload_to='noticias/',
        blank=True,
        null=True,
        verbose_name="Imagem de Destaque"
    )
    imagem_alt = models.CharField(
        max_length=200,
        blank=True,
        help_text="Texto alternativo para acessibilidade",
        verbose_name="Alt da Imagem"
    )
    
    # Relacionamentos
    autor = models.ForeignKey(
        Autor,
        on_delete=models.SET_NULL,
        null=True,
        related_name='noticias',
        verbose_name="Autor"
    )
    categorias = models.ManyToManyField(
        Categoria,
        related_name='noticias',
        verbose_name="Categorias"
    )
    
    # Controle de publicação
    publicado = models.BooleanField(
        default=False,
        verbose_name="Publicado",
        help_text="Marque para tornar a notícia visível no site"
    )
    destaque = models.BooleanField(
        default=False,
        verbose_name="Notícia em Destaque"
    )
    
    # Datas
    data_publicacao = models.DateTimeField(
        blank=True,
        null=True,
        verbose_name="Data de Publicação"
    )
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    
    # SEO
    meta_description = models.CharField(
        max_length=160,
        blank=True,
        help_text="Descrição para mecanismos de busca (até 160 caracteres)",
        verbose_name="Meta Description"
    )
    meta_keywords = models.CharField(
        max_length=250,
        blank=True,
        help_text="Palavras-chave separadas por vírgula",
        verbose_name="Meta Keywords"
    )
    
    # Estatísticas
    visualizacoes = models.PositiveIntegerField(
        default=0,
        verbose_name="Visualizações"
    )

    class Meta:
        verbose_name = "Notícia"
        verbose_name_plural = "Notícias"
        ordering = ['-data_publicacao', '-criado_em']
        indexes = [
            models.Index(fields=['-data_publicacao']),
            models.Index(fields=['slug']),
            models.Index(fields=['publicado']),
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.titulo)
        
        # Se está sendo publicado pela primeira vez, define a data
        if self.publicado and not self.data_publicacao:
            from django.utils import timezone
            self.data_publicacao = timezone.now()
        
        super().save(*args, **kwargs)

    def __str__(self):
        return self.titulo

    def incrementar_visualizacoes(self):
        """Incrementa o contador de visualizações"""
        self.visualizacoes += 1
        self.save(update_fields=['visualizacoes'])

    def total_comentarios_aprovados(self):
        """Retorna o total de comentários aprovados"""
        return self.comentarios.filter(aprovado=True).count()


class Comentario(models.Model):
    """Modelo para comentários dos visitantes"""
    noticia = models.ForeignKey(
        Noticia,
        on_delete=models.CASCADE,
        related_name='comentarios',
        verbose_name="Notícia"
    )
    
    # Dados do comentarista
    nome = models.CharField(max_length=150, verbose_name="Nome")
    email = models.EmailField(validators=[EmailValidator()])
    
    # Conteúdo
    comentario = models.TextField(
        max_length=1000,
        verbose_name="Comentário"
    )
    
    # Controle
    aprovado = models.BooleanField(
        default=False,
        verbose_name="Aprovado",
        help_text="Marque para tornar o comentário visível no site"
    )
    
    # Datas
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    
    # IP (opcional, para moderação)
    ip_address = models.GenericIPAddressField(
        blank=True,
        null=True,
        verbose_name="Endereço IP"
    )

    class Meta:
        verbose_name = "Comentário"
        verbose_name_plural = "Comentários"
        ordering = ['-criado_em']
        indexes = [
            models.Index(fields=['-criado_em']),
            models.Index(fields=['aprovado']),
            models.Index(fields=['noticia', 'aprovado']),
        ]

    def __str__(self):
        return f"Comentário de {self.nome} em {self.noticia.titulo}"

    def aprovar(self):
        """Aprova o comentário"""
        self.aprovado = True
        self.save(update_fields=['aprovado'])

    def reprovar(self):
        """Reprova o comentário"""
        self.aprovado = False
        self.save(update_fields=['aprovado'])


class Galeria(models.Model):
    """Modelo para obras de arte da galeria"""
    titulo = models.CharField(max_length=200, verbose_name="Título da Obra")
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    
    # Imagem
    imagem = models.ImageField(
        upload_to='galeria/',
        verbose_name="Imagem da Obra"
    )
    imagem_alt = models.CharField(
        max_length=200,
        help_text="Texto alternativo para acessibilidade",
        verbose_name="Alt da Imagem"
    )
    
    # Informações da obra
    artista = models.CharField(max_length=200, verbose_name="Artista")
    local = models.CharField(max_length=300, verbose_name="Local")
    descricao_antes = models.TextField(
        verbose_name="Descrição: Antes",
        help_text="Como era o local antes da intervenção"
    )
    descricao_depois = models.TextField(
        verbose_name="Descrição: Depois",
        help_text="Como ficou após a intervenção artística"
    )
    citacao = models.TextField(
        blank=True,
        verbose_name="Citação/Depoimento",
        help_text="Depoimento de morador ou envolvido no projeto"
    )
    
    # Controle
    ativo = models.BooleanField(
        default=True,
        verbose_name="Ativo",
        help_text="Marque para exibir na galeria"
    )
    ordem = models.PositiveIntegerField(
        default=0,
        verbose_name="Ordem de Exibição",
        help_text="Quanto menor o número, mais ao topo aparece"
    )
    
    # Datas
    data_criacao = models.DateField(
        verbose_name="Data de Criação da Obra",
        blank=True,
        null=True
    )
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Obra da Galeria"
        verbose_name_plural = "Galeria de Arte"
        ordering = ['ordem', '-data_criacao']
        indexes = [
            models.Index(fields=['ativo', 'ordem']),
            models.Index(fields=['slug']),
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.titulo)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.titulo


class Oficina(models.Model):
    """Modelo para atividades e oficinas"""
    titulo = models.CharField(max_length=200, verbose_name="Título da Oficina")
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    descricao = models.TextField(verbose_name="Descrição")
    
    # Informações da oficina
    data_hora = models.DateTimeField(verbose_name="Data e Hora")
    duracao_horas = models.PositiveIntegerField(
        verbose_name="Duração (em horas)",
        help_text="Exemplo: 3 para 3 horas"
    )
    local = models.CharField(max_length=300, verbose_name="Local")
    publico_alvo = models.CharField(
        max_length=300,
        verbose_name="Público-Alvo",
        help_text="Exemplo: Jovens de 12 a 18 anos"
    )
    
    # Vagas
    vagas_total = models.PositiveIntegerField(
        default=30,
        verbose_name="Total de Vagas"
    )
    vagas_ocupadas = models.PositiveIntegerField(
        default=0,
        verbose_name="Vagas Ocupadas"
    )
    
    # Controle
    ativa = models.BooleanField(
        default=True,
        verbose_name="Ativa",
        help_text="Marque para exibir no site"
    )
    inscricoes_abertas = models.BooleanField(
        default=True,
        verbose_name="Inscrições Abertas"
    )
    
    # Datas
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Oficina"
        verbose_name_plural = "Atividades e Oficinas"
        ordering = ['data_hora']
        indexes = [
            models.Index(fields=['ativa', 'data_hora']),
            models.Index(fields=['slug']),
        ]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.titulo)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.titulo

    def vagas_disponiveis(self):
        """Retorna número de vagas disponíveis"""
        return self.vagas_total - self.vagas_ocupadas

    def esta_lotada(self):
        """Verifica se a oficina está lotada"""
        return self.vagas_ocupadas >= self.vagas_total


class Depoimento(models.Model):
    """Modelo para depoimentos de participantes e parceiros"""
    TIPO_CHOICES = [
        ('participante', 'Participante'),
        ('morador', 'Morador'),
        ('parceiro', 'Parceiro/Organização'),
        ('voluntario', 'Voluntário'),
    ]
    
    nome = models.CharField(max_length=200, verbose_name="Nome")
    tipo = models.CharField(
        max_length=20,
        choices=TIPO_CHOICES,
        default='participante',
        verbose_name="Tipo de Depoente"
    )
    complemento = models.CharField(
        max_length=200,
        blank=True,
        verbose_name="Complemento",
        help_text="Exemplo: '17 anos', 'Morador', 'Nome da ONG'"
    )
    
    # Depoimento
    depoimento = models.TextField(
        max_length=1000,
        verbose_name="Depoimento"
    )
    
    # Foto (opcional)
    foto = models.ImageField(
        upload_to='depoimentos/',
        blank=True,
        null=True,
        verbose_name="Foto"
    )
    
    # Controle
    aprovado = models.BooleanField(
        default=False,
        verbose_name="Aprovado",
        help_text="Marque para exibir no site"
    )
    destaque = models.BooleanField(
        default=False,
        verbose_name="Destaque",
        help_text="Depoimentos em destaque aparecem primeiro"
    )
    ordem = models.PositiveIntegerField(
        default=0,
        verbose_name="Ordem de Exibição"
    )
    
    # Datas
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Depoimento"
        verbose_name_plural = "Depoimentos"
        ordering = ['-destaque', 'ordem', '-criado_em']
        indexes = [
            models.Index(fields=['aprovado', '-destaque']),
            models.Index(fields=['tipo']),
        ]

    def __str__(self):
        return f"{self.nome} ({self.get_tipo_display()})"


class Inscricao(models.Model):
    TIPO_CHOICES = [
        ('voluntario', 'Quero ser voluntário'),
        ('aluno', 'Quero participar das oficinas'),
        ('parceria', 'Quero propor uma parceria'),
        ('doacao', 'Quero realizar uma doação'),
        ('duvida', 'Tenho dúvidas ou sugestões'),
    ]

    nome = models.CharField(max_length=200, verbose_name="Nome completo")
    email = models.EmailField()
    telefone = models.CharField(max_length=30, verbose_name="Telefone/WhatsApp")
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    mensagem = models.TextField()
    origem = models.CharField(max_length=50, default='site', blank=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Inscrição"
        verbose_name_plural = "Inscrições"
        ordering = ['-criado_em']

    def __str__(self):
        return f"{self.nome} - {self.get_tipo_display()}"
