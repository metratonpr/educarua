from django.contrib import admin
from django.utils.html import format_html
from django.db.models import Count
from .models import Autor, Categoria, Noticia, Comentario, Galeria, Oficina, Depoimento, Inscricao


@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ['nome', 'email', 'total_noticias', 'ativo', 'criado_em']
    list_filter = ['ativo', 'criado_em']
    search_fields = ['nome', 'email']
    readonly_fields = ['criado_em', 'atualizado_em']
    
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('nome', 'email', 'foto')
        }),
        ('Sobre o Autor', {
            'fields': ('bio',)
        }),
        ('Status', {
            'fields': ('ativo',)
        }),
        ('Datas', {
            'fields': ('criado_em', 'atualizado_em'),
            'classes': ('collapse',)
        }),
    )
    
    def total_noticias(self, obj):
        return obj.noticias.count()
    total_noticias.short_description = 'Total de Notícias'


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'slug', 'cor_preview', 'total_noticias', 'ativa', 'criado_em']
    list_filter = ['ativa', 'criado_em']
    search_fields = ['nome', 'descricao']
    prepopulated_fields = {'slug': ('nome',)}
    readonly_fields = ['criado_em']
    
    fieldsets = (
        ('Informações Básicas', {
            'fields': ('nome', 'slug', 'descricao')
        }),
        ('Aparência', {
            'fields': ('cor',)
        }),
        ('Status', {
            'fields': ('ativa',)
        }),
    )
    
    def cor_preview(self, obj):
        return format_html(
            '<span style="background-color: {}; padding: 5px 15px; border-radius: 3px; color: white;">{}</span>',
            obj.cor, obj.cor
        )
    cor_preview.short_description = 'Cor'
    
    def total_noticias(self, obj):
        return obj.noticias.filter(publicado=True).count()
    total_noticias.short_description = 'Notícias Publicadas'


class ComentarioInline(admin.TabularInline):
    model = Comentario
    extra = 0
    readonly_fields = ['nome', 'email', 'comentario', 'criado_em', 'ip_address']
    fields = ['nome', 'email', 'comentario', 'aprovado', 'criado_em']
    can_delete = True
    show_change_link = True


@admin.register(Noticia)
class NoticiaAdmin(admin.ModelAdmin):
    list_display = [
        'titulo', 
        'autor', 
        'status_publicacao', 
        'destaque',
        'visualizacoes',
        'total_comentarios',
        'data_publicacao'
    ]
    list_filter = [
        'publicado', 
        'destaque', 
        'categorias', 
        'autor',
        'data_publicacao',
        'criado_em'
    ]
    search_fields = ['titulo', 'subtitulo', 'conteudo', 'resumo']
    prepopulated_fields = {'slug': ('titulo',)}
    readonly_fields = [
        'criado_em', 
        'atualizado_em', 
        'visualizacoes',
        'total_comentarios_display'
    ]
    filter_horizontal = ['categorias']
    date_hierarchy = 'data_publicacao'
    inlines = [ComentarioInline]
    
    fieldsets = (
        ('Informações Principais', {
            'fields': ('titulo', 'slug', 'subtitulo', 'autor')
        }),
        ('Conteúdo', {
            'fields': ('resumo', 'conteudo')
        }),
        ('Imagem de Destaque', {
            'fields': ('imagem_destaque', 'imagem_alt'),
            'classes': ('collapse',)
        }),
        ('Categorização', {
            'fields': ('categorias',)
        }),
        ('Publicação', {
            'fields': ('publicado', 'destaque', 'data_publicacao')
        }),
        ('SEO', {
            'fields': ('meta_description', 'meta_keywords'),
            'classes': ('collapse',)
        }),
        ('Estatísticas', {
            'fields': ('visualizacoes', 'total_comentarios_display'),
            'classes': ('collapse',)
        }),
        ('Datas do Sistema', {
            'fields': ('criado_em', 'atualizado_em'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['publicar_noticias', 'despublicar_noticias', 'marcar_destaque', 'desmarcar_destaque']
    
    def status_publicacao(self, obj):
        if obj.publicado:
            return format_html(
                '<span style="color: green; font-weight: bold;">✓ Publicado</span>'
            )
        return format_html(
            '<span style="color: orange; font-weight: bold;">○ Rascunho</span>'
        )
    status_publicacao.short_description = 'Status'
    
    def total_comentarios(self, obj):
        total = obj.comentarios.count()
        aprovados = obj.comentarios.filter(aprovado=True).count()
        return f"{aprovados}/{total}"
    total_comentarios.short_description = 'Comentários (Aprov./Total)'
    
    def total_comentarios_display(self, obj):
        return self.total_comentarios(obj)
    total_comentarios_display.short_description = 'Comentários Aprovados/Total'
    
    def publicar_noticias(self, request, queryset):
        from django.utils import timezone
        updated = 0
        for noticia in queryset:
            if not noticia.publicado:
                noticia.publicado = True
                if not noticia.data_publicacao:
                    noticia.data_publicacao = timezone.now()
                noticia.save()
                updated += 1
        self.message_user(request, f'{updated} notícia(s) publicada(s) com sucesso.')
    publicar_noticias.short_description = "Publicar notícias selecionadas"
    
    def despublicar_noticias(self, request, queryset):
        updated = queryset.update(publicado=False)
        self.message_user(request, f'{updated} notícia(s) despublicada(s) com sucesso.')
    despublicar_noticias.short_description = "Despublicar notícias selecionadas"
    
    def marcar_destaque(self, request, queryset):
        updated = queryset.update(destaque=True)
        self.message_user(request, f'{updated} notícia(s) marcada(s) como destaque.')
    marcar_destaque.short_description = "Marcar como destaque"
    
    def desmarcar_destaque(self, request, queryset):
        updated = queryset.update(destaque=False)
        self.message_user(request, f'{updated} notícia(s) desmarcada(s) como destaque.')
    desmarcar_destaque.short_description = "Desmarcar destaque"


@admin.register(Comentario)
class ComentarioAdmin(admin.ModelAdmin):
    list_display = [
        'nome',
        'noticia',
        'comentario_resumo',
        'status_aprovacao',
        'criado_em'
    ]
    list_filter = ['aprovado', 'criado_em']
    search_fields = ['nome', 'email', 'comentario', 'noticia__titulo']
    readonly_fields = ['criado_em', 'atualizado_em', 'ip_address']
    date_hierarchy = 'criado_em'
    
    fieldsets = (
        ('Notícia', {
            'fields': ('noticia',)
        }),
        ('Autor do Comentário', {
            'fields': ('nome', 'email', 'ip_address')
        }),
        ('Comentário', {
            'fields': ('comentario',)
        }),
        ('Moderação', {
            'fields': ('aprovado',)
        }),
        ('Datas', {
            'fields': ('criado_em', 'atualizado_em'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['aprovar_comentarios', 'reprovar_comentarios']
    
    def comentario_resumo(self, obj):
        return obj.comentario[:50] + '...' if len(obj.comentario) > 50 else obj.comentario
    comentario_resumo.short_description = 'Comentário'
    
    def status_aprovacao(self, obj):
        if obj.aprovado:
            return format_html(
                '<span style="color: green; font-weight: bold;">✓ Aprovado</span>'
            )
        return format_html(
            '<span style="color: red; font-weight: bold;">✗ Pendente</span>'
        )
    status_aprovacao.short_description = 'Status'
    
    def aprovar_comentarios(self, request, queryset):
        updated = queryset.update(aprovado=True)
        self.message_user(request, f'{updated} comentário(s) aprovado(s) com sucesso.')
    aprovar_comentarios.short_description = "Aprovar comentários selecionados"
    
    def reprovar_comentarios(self, request, queryset):
        updated = queryset.update(aprovado=False)
        self.message_user(request, f'{updated} comentário(s) reprovado(s) com sucesso.')
    reprovar_comentarios.short_description = "Reprovar comentários selecionados"


@admin.register(Galeria)
class GaleriaAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'artista', 'local', 'data_criacao', 'ativo', 'ordem']
    list_filter = ['ativo', 'data_criacao', 'criado_em']
    search_fields = ['titulo', 'artista', 'local', 'descricao_antes', 'descricao_depois']
    prepopulated_fields = {'slug': ('titulo',)}
    readonly_fields = ['criado_em', 'atualizado_em']
    list_editable = ['ordem', 'ativo']
    
    fieldsets = (
        ('Informações Principais', {
            'fields': ('titulo', 'slug', 'artista', 'local')
        }),
        ('Imagem', {
            'fields': ('imagem', 'imagem_alt')
        }),
        ('Descrição da Transformação', {
            'fields': ('descricao_antes', 'descricao_depois', 'citacao')
        }),
        ('Configurações de Exibição', {
            'fields': ('ativo', 'ordem', 'data_criacao')
        }),
        ('Datas do Sistema', {
            'fields': ('criado_em', 'atualizado_em'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['ativar_obras', 'desativar_obras']
    
    def ativar_obras(self, request, queryset):
        updated = queryset.update(ativo=True)
        self.message_user(request, f'{updated} obra(s) ativada(s) com sucesso.')
    ativar_obras.short_description = "Ativar obras selecionadas"
    
    def desativar_obras(self, request, queryset):
        updated = queryset.update(ativo=False)
        self.message_user(request, f'{updated} obra(s) desativada(s) com sucesso.')
    desativar_obras.short_description = "Desativar obras selecionadas"


@admin.register(Oficina)
class OficinaAdmin(admin.ModelAdmin):
    list_display = [
        'titulo',
        'data_hora',
        'local',
        'vagas_info',
        'inscricoes_status',
        'ativa'
    ]
    list_filter = ['ativa', 'inscricoes_abertas', 'data_hora']
    search_fields = ['titulo', 'descricao', 'local', 'publico_alvo']
    prepopulated_fields = {'slug': ('titulo',)}
    readonly_fields = ['criado_em', 'atualizado_em', 'vagas_disponiveis_display']
    list_editable = ['ativa']
    date_hierarchy = 'data_hora'
    
    fieldsets = (
        ('Informações Principais', {
            'fields': ('titulo', 'slug', 'descricao')
        }),
        ('Data e Local', {
            'fields': ('data_hora', 'duracao_horas', 'local')
        }),
        ('Público e Vagas', {
            'fields': (
                'publico_alvo',
                'vagas_total',
                'vagas_ocupadas',
                'vagas_disponiveis_display'
            )
        }),
        ('Configurações', {
            'fields': ('ativa', 'inscricoes_abertas')
        }),
        ('Datas do Sistema', {
            'fields': ('criado_em', 'atualizado_em'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['ativar_oficinas', 'desativar_oficinas', 'abrir_inscricoes', 'fechar_inscricoes']
    
    def vagas_info(self, obj):
        disponiveis = obj.vagas_disponiveis()
        if disponiveis == 0:
            cor = 'red'
            status = 'LOTADA'
        elif disponiveis <= 5:
            cor = 'orange'
            status = f'{disponiveis} vagas'
        else:
            cor = 'green'
            status = f'{disponiveis} vagas'
        
        return format_html(
            '<span style="color: {}; font-weight: bold;">{}</span>',
            cor, status
        )
    vagas_info.short_description = 'Vagas Disponíveis'
    
    def inscricoes_status(self, obj):
        if obj.inscricoes_abertas:
            return format_html(
                '<span style="color: green; font-weight: bold;">✓ Abertas</span>'
            )
        return format_html(
            '<span style="color: red; font-weight: bold;">✗ Fechadas</span>'
        )
    inscricoes_status.short_description = 'Inscrições'
    
    def vagas_disponiveis_display(self, obj):
        return f"{obj.vagas_disponiveis()} de {obj.vagas_total}"
    vagas_disponiveis_display.short_description = 'Vagas Disponíveis'
    
    def ativar_oficinas(self, request, queryset):
        updated = queryset.update(ativa=True)
        self.message_user(request, f'{updated} oficina(s) ativada(s) com sucesso.')
    ativar_oficinas.short_description = "Ativar oficinas selecionadas"
    
    def desativar_oficinas(self, request, queryset):
        updated = queryset.update(ativa=False)
        self.message_user(request, f'{updated} oficina(s) desativada(s) com sucesso.')
    desativar_oficinas.short_description = "Desativar oficinas selecionadas"
    
    def abrir_inscricoes(self, request, queryset):
        updated = queryset.update(inscricoes_abertas=True)
        self.message_user(request, f'Inscrições abertas para {updated} oficina(s).')
    abrir_inscricoes.short_description = "Abrir inscrições"
    
    def fechar_inscricoes(self, request, queryset):
        updated = queryset.update(inscricoes_abertas=False)
        self.message_user(request, f'Inscrições fechadas para {updated} oficina(s).')
    fechar_inscricoes.short_description = "Fechar inscrições"


@admin.register(Depoimento)
class DepoimentoAdmin(admin.ModelAdmin):
    list_display = [
        'nome',
        'tipo',
        'depoimento_resumo',
        'status_aprovacao',
        'destaque',
        'ordem'
    ]
    list_filter = ['aprovado', 'destaque', 'tipo', 'criado_em']
    search_fields = ['nome', 'depoimento', 'complemento']
    readonly_fields = ['criado_em', 'atualizado_em']
    list_editable = ['ordem', 'destaque']
    
    fieldsets = (
        ('Informações do Depoente', {
            'fields': ('nome', 'tipo', 'complemento', 'foto')
        }),
        ('Depoimento', {
            'fields': ('depoimento',)
        }),
        ('Configurações de Exibição', {
            'fields': ('aprovado', 'destaque', 'ordem')
        }),
        ('Datas do Sistema', {
            'fields': ('criado_em', 'atualizado_em'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['aprovar_depoimentos', 'reprovar_depoimentos', 'marcar_destaque', 'desmarcar_destaque']
    
    def depoimento_resumo(self, obj):
        return obj.depoimento[:60] + '...' if len(obj.depoimento) > 60 else obj.depoimento
    depoimento_resumo.short_description = 'Depoimento'
    
    def status_aprovacao(self, obj):
        if obj.aprovado:
            return format_html(
                '<span style="color: green; font-weight: bold;">✓ Aprovado</span>'
            )
        return format_html(
            '<span style="color: red; font-weight: bold;">✗ Pendente</span>'
        )
    status_aprovacao.short_description = 'Status'
    
    def aprovar_depoimentos(self, request, queryset):
        updated = queryset.update(aprovado=True)
        self.message_user(request, f'{updated} depoimento(s) aprovado(s) com sucesso.')
    aprovar_depoimentos.short_description = "Aprovar depoimentos selecionados"
    
    def reprovar_depoimentos(self, request, queryset):
        updated = queryset.update(aprovado=False)
        self.message_user(request, f'{updated} depoimento(s) reprovado(s) com sucesso.')
    reprovar_depoimentos.short_description = "Reprovar depoimentos selecionados"
    
    def marcar_destaque(self, request, queryset):
        updated = queryset.update(destaque=True)
        self.message_user(request, f'{updated} depoimento(s) marcado(s) como destaque.')
    marcar_destaque.short_description = "Marcar como destaque"
    
    def desmarcar_destaque(self, request, queryset):
        updated = queryset.update(destaque=False)
        self.message_user(request, f'{updated} depoimento(s) desmarcado(s) como destaque.')
    desmarcar_destaque.short_description = "Desmarcar destaque"


@admin.register(Inscricao)
class InscricaoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'email', 'telefone', 'tipo', 'criado_em']
    list_filter = ['tipo', 'criado_em']
    search_fields = ['nome', 'email', 'telefone', 'mensagem']
    readonly_fields = ['criado_em']
    fieldsets = (
        ('Dados do participante', {
            'fields': ('nome', 'email', 'telefone', 'tipo')
        }),
        ('Mensagem', {
            'fields': ('mensagem', 'origem')
        }),
        ('Registro', {
            'fields': ('criado_em',),
            'classes': ('collapse',)
        }),
    )

