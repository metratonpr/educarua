#!/usr/bin/env python
"""Popula o banco com dados de demonstracao."""
import os
from datetime import timedelta
from pathlib import Path

import django
from django.core.files.base import ContentFile
from django.utils import timezone

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from blog.models import (  # noqa: E402
    Autor,
    Categoria,
    Comentario,
    Depoimento,
    Galeria,
    Noticia,
    Oficina,
)

BASE_DIR = Path(__file__).resolve().parent
IMAGENS_DIR = BASE_DIR / 'static' / 'imagens'
PLACEHOLDER_IMAGE = IMAGENS_DIR / 'placeholder.png'


def carregar_imagem(nome_arquivo=None):
    caminho = IMAGENS_DIR / nome_arquivo if nome_arquivo else PLACEHOLDER_IMAGE
    if not caminho.exists():
        caminho = PLACEHOLDER_IMAGE
    return ContentFile(caminho.read_bytes(), name=caminho.name)


def criar_autores():
    print('Criando autores...')
    autores_data = [
        {
            'nome': 'Maria Silva',
            'email': 'maria@grafitequetransforma.org.br',
            'bio': 'Coordenadora do projeto e artista urbana com 10 anos de trabalho.',
            'ativo': True,
        },
        {
            'nome': 'Joao Santos',
            'email': 'joao@grafitequetransforma.org.br',
            'bio': 'Educador social e instrutor das oficinas presenciais.',
            'ativo': True,
        },
        {
            'nome': 'Ana Paula',
            'email': 'ana@grafitequetransforma.org.br',
            'bio': 'Jornalista voluntaria e conteudista do blog.',
            'ativo': True,
        },
    ]

    autores = []
    for dados in autores_data:
        autor, created = Autor.objects.get_or_create(email=dados['email'], defaults=dados)
        autores.append(autor)
        status = 'criado' if created else 'existente'
        print(f"  - Autor {status}: {autor.nome}")
    return autores


def criar_categorias():
    print('\nCriando categorias...')
    categorias_data = [
        {'nome': 'Oficinas', 'descricao': 'Noticias sobre oficinas', 'cor': '#8A2BE2', 'ativa': True},
        {'nome': 'Murais', 'descricao': 'Projetos de arte urbana', 'cor': '#FF8C00', 'ativa': True},
        {'nome': 'Parcerias', 'descricao': 'Novas colaboracoes', 'cor': '#4169E1', 'ativa': True},
        {'nome': 'Eventos', 'descricao': 'Eventos e acoes especiais', 'cor': '#00B050', 'ativa': True},
        {'nome': 'Depoimentos', 'descricao': 'Historias inspiradoras', 'cor': '#DC143C', 'ativa': True},
    ]

    categorias = []
    for dados in categorias_data:
        categoria, created = Categoria.objects.get_or_create(nome=dados['nome'], defaults=dados)
        categorias.append(categoria)
        status = 'criada' if created else 'existente'
        print(f"  - Categoria {status}: {categoria.nome}")
    return categorias


def criar_noticias(autores, categorias):
    print('\nCriando noticias...')
    agora = timezone.now()
    noticias_data = [
        {
            'titulo': 'Nova oficina leva cores para a Comunidade X',
            'subtitulo': 'Trinta jovens participaram do encontro',
            'resumo': 'A oficina apresentou tecnicas basicas de grafite e resultou em um mural coletivo.',
            'conteudo': '<p>Os participantes aprenderam sobre historia do grafite, preparacao de tracos e criacao de personagens.</p>',
            'autor': autores[0],
            'categorias': [categorias[0], categorias[3]],
            'publicado': True,
            'destaque': True,
            'data_publicacao': agora - timedelta(days=5),
            'meta_description': 'Oficina de grafite transforma a Comunidade X.',
            'meta_keywords': 'oficina, grafite, juventude',
        },
        {
            'titulo': 'Mural Renascimento Urbano vira ponto turistico',
            'subtitulo': 'Projeto atrai visitantes para o centro',
            'resumo': 'O mural conta a historia da cidade e movimenta a economia local.',
            'conteudo': '<p>Com 15 metros, o mural retrata a evolucao da cidade e valoriza artistas locais.</p>',
            'autor': autores[1],
            'categorias': [categorias[1], categorias[3]],
            'publicado': True,
            'destaque': True,
            'data_publicacao': agora - timedelta(days=12),
            'meta_description': 'Mural renova a praca central e gera turismo.',
            'meta_keywords': 'mural, turismo, arte urbana',
        },
        {
            'titulo': 'Parceria garante materiais para novas turmas',
            'subtitulo': 'Empresa doa 100 latas de spray',
            'resumo': 'A doacao garante a realizacao de cinco oficinas ate o final do semestre.',
            'conteudo': '<p>A parceria com a Empresa Y reforca o compromisso com a formacao artistica.</p>',
            'autor': autores[2],
            'categorias': [categorias[2]],
            'publicado': True,
            'destaque': False,
            'data_publicacao': agora - timedelta(days=20),
            'meta_description': 'Parceria financia oficinas e murais.',
            'meta_keywords': 'parceria, doacao, materiais',
        },
        {
            'titulo': 'Lucas conta como o grafite mudou sua vida',
            'subtitulo': 'Ex-aluno e agora instrutor voluntario',
            'resumo': 'Lucas encontrou na arte urbana um novo proposito e hoje ajuda outros jovens.',
            'conteudo': '<p>A historia de Lucas inspira novos participantes a acreditarem no seu potencial.</p>',
            'autor': autores[2],
            'categorias': [categorias[4]],
            'publicado': True,
            'destaque': False,
            'data_publicacao': agora - timedelta(days=30),
            'meta_description': 'Depoimento de ex-aluno mostra impacto do projeto.',
            'meta_keywords': 'depoimento, grafite, transformacao',
        },
    ]

    noticias = []
    for dados in noticias_data:
        categorias_rel = dados.pop('categorias')
        noticia, created = Noticia.objects.get_or_create(titulo=dados['titulo'], defaults=dados)
        if created:
            noticia.categorias.set(categorias_rel)
        noticias.append(noticia)
        status = 'criada' if created else 'existente'
        print(f"  - Noticia {status}: {noticia.titulo}")
    return noticias


def criar_comentarios(noticias):
    print('\nCriando comentarios...')
    comentarios_data = [
        {
            'noticia': noticias[0],
            'nome': 'Julia Costa',
            'email': 'julia@example.com',
            'comentario': 'Participei dessa oficina e amei a experiencia!',
            'aprovado': True,
        },
        {
            'noticia': noticias[1],
            'nome': 'Marcos Ferreira',
            'email': 'marcos@example.com',
            'comentario': 'O mural ficou incrivel. Visito a praca toda semana.',
            'aprovado': True,
        },
        {
            'noticia': noticias[2],
            'nome': 'Amanda Silva',
            'email': 'amanda@example.com',
            'comentario': 'Que alegria ver empresas apoiando iniciativas sociais.',
            'aprovado': True,
        },
        {
            'noticia': noticias[3],
            'nome': 'Rafael Souza',
            'email': 'rafael@example.com',
            'comentario': 'Historias como a do Lucas nos motivam a continuar.',
            'aprovado': False,
        },
    ]

    for dados in comentarios_data:
        comentario, created = Comentario.objects.get_or_create(
            noticia=dados['noticia'],
            email=dados['email'],
            defaults=dados,
        )
        status = 'criado' if created else 'existente'
        print(f"  - Comentario {status}: {comentario.nome}")


def criar_galeria():
    print('\nCriando galerias...')
    obras = [
        {
            'titulo': 'Mural Horizonte Vivo',
            'artista': 'Coletivo Grafiteiros',
            'local': 'Praca Central',
            'descricao_antes': 'Parede sem pintura e pichada.',
            'descricao_depois': 'Mural colorido com elementos naturais e urbanos.',
            'citacao': 'A praca ganhou nova vida.',
            'imagem_nome': None,
            'imagem_alt': 'Mural Horizonte Vivo',
            'ordem': 1,
        },
        {
            'titulo': 'Esperanca em Cores',
            'artista': 'Ana Paula',
            'local': 'Escola Municipal Horizonte',
            'descricao_antes': 'Muro cinza e sem graca.',
            'descricao_depois': 'Arte feita pelos alunos com mensagens positivas.',
            'citacao': 'Os estudantes agora se sentem parte da escola.',
            'imagem_nome': None,
            'imagem_alt': 'Mural Esperanca em Cores',
            'ordem': 2,
        },
        {
            'titulo': 'Memorias da Comunidade',
            'artista': 'Lucas Vieira',
            'local': 'Centro Cultural Vila Nova',
            'descricao_antes': 'Parede de concreto com infiltracoes.',
            'descricao_depois': 'Mural com personagens inspirados nos moradores.',
            'citacao': 'Cada detalhe conta uma historia real.',
            'imagem_nome': None,
            'imagem_alt': 'Mural Memorias da Comunidade',
            'ordem': 3,
        },
    ]

    for dados in obras:
        imagem_nome = dados.pop('imagem_nome')
        galeria, created = Galeria.objects.get_or_create(titulo=dados['titulo'], defaults=dados)
        if created or not galeria.imagem:
            arquivo = carregar_imagem(imagem_nome)
            galeria.imagem.save(arquivo.name, arquivo, save=True)
        status = 'criada' if created else 'atualizada'
        print(f"  - Obra {status}: {galeria.titulo}")


def criar_oficinas():
    print('\nCriando oficinas...')
    agora = timezone.now()
    oficinas_data = [
        {
            'titulo': 'Oficina de Grafite Basico',
            'descricao': 'Introducao ao uso de sprays e criacao de letras.',
            'data_hora': agora + timezone.timedelta(days=7, hours=3),
            'duracao_horas': 3,
            'local': 'Centro Cultural Bairro Feliz',
            'publico_alvo': 'Jovens de 12 a 18 anos',
            'vagas_total': 25,
            'vagas_ocupadas': 8,
            'inscricoes_abertas': True,
            'ativa': True,
        },
        {
            'titulo': 'Workshop de Stencil Art',
            'descricao': 'Crie matrizes e aplique em diferentes superficies.',
            'data_hora': agora + timezone.timedelta(days=12, hours=5),
            'duracao_horas': 4,
            'local': 'Praca da Harmonia',
            'publico_alvo': 'Jovens de 15 a 22 anos',
            'vagas_total': 20,
            'vagas_ocupadas': 18,
            'inscricoes_abertas': True,
            'ativa': True,
        },
        {
            'titulo': 'Imersao em Arte Urbana',
            'descricao': 'Processo completo para criacao de murais coletivos.',
            'data_hora': agora + timezone.timedelta(days=20, hours=2),
            'duracao_horas': 6,
            'local': 'Centro Criativo Vila Nova',
            'publico_alvo': 'Adultos e educadores',
            'vagas_total': 30,
            'vagas_ocupadas': 30,
            'inscricoes_abertas': False,
            'ativa': True,
        },
    ]

    for dados in oficinas_data:
        oficina, created = Oficina.objects.get_or_create(titulo=dados['titulo'], defaults=dados)
        status = 'criada' if created else 'existente'
        print(f"  - Oficina {status}: {oficina.titulo}")


def criar_depoimentos():
    print('\nCriando depoimentos...')
    depoimentos_data = [
        {
            'nome': 'Ana Clara',
            'tipo': 'participante',
            'complemento': '17 anos',
            'depoimento': 'Participar das oficinas mudou minha visao sobre o bairro.',
            'aprovado': True,
            'destaque': True,
            'ordem': 1,
        },
        {
            'nome': 'Carlos Eduardo',
            'tipo': 'morador',
            'complemento': 'Morador da Vila Nova',
            'depoimento': 'Os murais trouxeram cor e orgulho para a comunidade.',
            'aprovado': True,
            'destaque': False,
            'ordem': 2,
        },
        {
            'nome': 'ONG Caminhos Futuros',
            'tipo': 'parceiro',
            'complemento': '',
            'depoimento': 'A parceria com o projeto amplia nosso impacto com jovens.',
            'aprovado': True,
            'destaque': False,
            'ordem': 3,
        },
    ]

    for dados in depoimentos_data:
        depoimento, created = Depoimento.objects.get_or_create(
            nome=dados['nome'],
            depoimento=dados['depoimento'],
            defaults=dados,
        )
        status = 'criado' if created else 'existente'
        print(f"  - Depoimento {status}: {depoimento.nome}")


def main():
    print('=' * 60)
    print('POPULANDO BANCO DE DADOS - GRAFITE QUE TRANSFORMA')
    print('=' * 60)

    autores = criar_autores()
    categorias = criar_categorias()
    noticias = criar_noticias(autores, categorias)
    criar_comentarios(noticias)
    criar_galeria()
    criar_oficinas()
    criar_depoimentos()

    print('\nResumo atual:')
    print(f"  - {Autor.objects.count()} autores")
    print(f"  - {Categoria.objects.count()} categorias")
    print(f"  - {Noticia.objects.count()} noticias")
    print(f"  - {Comentario.objects.count()} comentarios")
    print(f"  - {Galeria.objects.count()} obras na galeria")
    print(f"  - {Oficina.objects.count()} oficinas")
    print(f"  - {Depoimento.objects.count()} depoimentos")


if __name__ == '__main__':
    main()
