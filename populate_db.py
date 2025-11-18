#!/usr/bin/env python
"""
Script para popular o banco de dados com dados de exemplo
Execute: python populate_db.py
"""
import os
import django
from datetime import datetime, timedelta
from django.utils import timezone

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from blog.models import Autor, Categoria, Noticia, Comentario


def criar_autores():
    """Criar autores de exemplo"""
    print("Criando autores...")
    
    autores_data = [
        {
            'nome': 'Maria Silva',
            'email': 'maria@grafitequetransforma.org.br',
            'bio': 'Coordenadora do projeto e artista de rua há 10 anos.',
            'ativo': True
        },
        {
            'nome': 'João Santos',
            'email': 'joao@grafitequetransforma.org.br',
            'bio': 'Educador social e instrutor de oficinas de grafite.',
            'ativo': True
        },
        {
            'nome': 'Ana Paula',
            'email': 'ana@grafitequetransforma.org.br',
            'bio': 'Jornalista e voluntária do projeto.',
            'ativo': True
        },
    ]
    
    autores = []
    for data in autores_data:
        autor, created = Autor.objects.get_or_create(
            email=data['email'],
            defaults=data
        )
        autores.append(autor)
        if created:
            print(f"  ✓ Autor criado: {autor.nome}")
        else:
            print(f"  - Autor já existe: {autor.nome}")
    
    return autores


def criar_categorias():
    """Criar categorias de exemplo"""
    print("\nCriando categorias...")
    
    categorias_data = [
        {
            'nome': 'Oficinas',
            'descricao': 'Notícias sobre oficinas e workshops realizados',
            'cor': '#8A2BE2',
            'ativa': True
        },
        {
            'nome': 'Murais',
            'descricao': 'Novos murais e projetos de arte urbana',
            'cor': '#FF8C00',
            'ativa': True
        },
        {
            'nome': 'Parcerias',
            'descricao': 'Anúncios de novas parcerias e colaborações',
            'cor': '#4169E1',
            'ativa': True
        },
        {
            'nome': 'Eventos',
            'descricao': 'Eventos, exposições e atividades especiais',
            'cor': '#00B050',
            'ativa': True
        },
        {
            'nome': 'Depoimentos',
            'descricao': 'Histórias e depoimentos de participantes',
            'cor': '#DC143C',
            'ativa': True
        },
    ]
    
    categorias = []
    for data in categorias_data:
        categoria, created = Categoria.objects.get_or_create(
            nome=data['nome'],
            defaults=data
        )
        categorias.append(categoria)
        if created:
            print(f"  ✓ Categoria criada: {categoria.nome}")
        else:
            print(f"  - Categoria já existe: {categoria.nome}")
    
    return categorias


def criar_noticias(autores, categorias):
    """Criar notícias de exemplo"""
    print("\nCriando notícias...")
    
    noticias_data = [
        {
            'titulo': 'Nova Oficina de Grafite Empodera Jovens da Comunidade X',
            'subtitulo': 'Projeto realiza mais uma oficina com participação de 30 jovens',
            'resumo': 'A mais recente oficina do projeto, realizada na Comunidade X, reuniu 30 jovens que aprenderam técnicas de grafite e criaram um mural coletivo inspirador sobre os sonhos da juventude.',
            'conteudo': '''
                <h2>Transformação através da Arte</h2>
                <p>No último sábado, dia 10 de novembro, o projeto "Grafite que Transforma" realizou mais uma oficina de sucesso na Comunidade X. Com a participação de 30 jovens entre 12 e 18 anos, a atividade proporcionou não apenas o aprendizado de técnicas de grafite, mas também um espaço de expressão e criatividade.</p>
                
                <h3>Aprendendo e Criando</h3>
                <p>Durante todo o dia, os participantes tiveram aulas teóricas sobre a história do grafite, suas diferentes técnicas e estilos. Na parte prática, cada jovem teve a oportunidade de manusear os sprays e criar suas próprias artes em painéis individuais.</p>
                
                <h3>Mural Coletivo</h3>
                <p>O ponto alto da oficina foi a criação de um mural coletivo de 15 metros que agora embeleza a praça principal da comunidade. O tema escolhido pelos próprios jovens foi "Nossos Sonhos", resultando em uma obra vibrante que reflete as aspirações dessa juventude.</p>
                
                <p>"Ver a transformação dos jovens ao longo do dia é indescritível. Eles começam tímidos e terminam orgulhosos de suas criações", comenta Maria Silva, coordenadora do projeto.</p>
            ''',
            'autor': autores[0],
            'categorias': [categorias[0], categorias[3]],
            'publicado': True,
            'destaque': True,
            'data_publicacao': timezone.now() - timedelta(days=8),
            'meta_description': 'Nova oficina de grafite capacita 30 jovens na Comunidade X com técnicas de arte urbana.',
            'meta_keywords': 'oficina, grafite, jovens, comunidade, arte urbana'
        },
        {
            'titulo': 'Mural "Renascimento Urbano" Revitaliza Praça Central e Atrai Turistas',
            'subtitulo': 'Grande mural transforma paisagem urbana e se torna atração turística',
            'resumo': 'Nosso último grande mural, "Renascimento Urbano", foi concluído na praça principal da cidade, transformando o local e atraindo visitantes. O projeto contou com a participação de artistas locais e alunos das oficinas.',
            'conteudo': '''
                <h2>Arte que Revitaliza</h2>
                <p>Após três semanas de trabalho intenso, o mural "Renascimento Urbano" foi inaugurado na praça central da cidade. Com impressionantes 50 metros de extensão, a obra já se tornou um dos pontos turísticos mais fotografados da região.</p>
                
                <h3>Processo Colaborativo</h3>
                <p>O projeto contou com a colaboração de 5 artistas profissionais e 15 alunos das nossas oficinas, que trabalharam lado a lado na criação desta obra monumental. O mural retrata a evolução da cidade, desde suas origens até sua transformação em um polo cultural vibrante.</p>
                
                <h3>Impacto no Turismo</h3>
                <p>Segundo dados da Secretaria de Turismo, houve um aumento de 40% no número de visitantes na praça desde a inauguração do mural. Muitos turistas fazem questão de registrar fotos com a obra de fundo.</p>
            ''',
            'autor': autores[1],
            'categorias': [categorias[1], categorias[3]],
            'publicado': True,
            'destaque': True,
            'data_publicacao': timezone.now() - timedelta(days=17),
            'meta_description': 'Mural Renascimento Urbano revitaliza praça central e atrai turistas para a cidade.',
            'meta_keywords': 'mural, arte urbana, turismo, praça, revitalização'
        },
        {
            'titulo': 'Sucesso da Parceria com a Empresa Y: Mais Sprays para Nossos Artistas!',
            'subtitulo': 'Doação de 100 latas de spray impulsiona próximos projetos',
            'resumo': 'Agradecemos imensamente à Empresa Y pela generosa doação de mais de 100 latas de spray, que serão utilizadas em nossas próximas oficinas e murais. Essa parceria é vital para a continuidade do projeto.',
            'conteudo': '''
                <h2>Parceria Estratégica</h2>
                <p>O projeto "Grafite que Transforma" anuncia com grande satisfação a parceria firmada com a Empresa Y, fabricante de tintas e materiais para arte urbana. A doação de 100 latas de spray profissional representa um investimento de aproximadamente R$ 5.000 e permitirá a realização de pelo menos 5 oficinas nos próximos meses.</p>
                
                <h3>Materiais de Qualidade</h3>
                <p>A qualidade dos materiais doados é excepcional, incluindo sprays de alta cobertura em diversas cores, permitindo que nossos alunos e artistas criem obras ainda mais impressionantes.</p>
                
                <h3>Responsabilidade Social</h3>
                <p>Para a Empresa Y, essa parceria faz parte de seu programa de responsabilidade social, apoiando iniciativas culturais que promovem inclusão e transformação social através da arte.</p>
            ''',
            'autor': autores[2],
            'categorias': [categorias[2]],
            'publicado': True,
            'destaque': True,
            'data_publicacao': timezone.now() - timedelta(days=23),
            'meta_description': 'Parceria com Empresa Y garante materiais para oficinas de grafite do projeto.',
            'meta_keywords': 'parceria, doação, sprays, materiais, apoio'
        },
        {
            'titulo': 'Depoimento: "O Grafite Salvou Minha Vida"',
            'subtitulo': 'Ex-aluno conta como o projeto mudou sua trajetória',
            'resumo': 'Lucas, 19 anos, conta como participar do projeto mudou completamente sua vida, tirando-o de um caminho perigoso e dando-lhe uma profissão e propósito.',
            'conteudo': '''
                <h2>História de Transformação</h2>
                <p>Lucas tem 19 anos e hoje é um dos artistas de grafite mais promissores da cidade. Mas nem sempre foi assim. Há três anos, ele estava à beira de tomar decisões que poderiam ter mudado sua vida para sempre - e não para melhor.</p>
                
                <h3>O Encontro com a Arte</h3>
                <p>"Eu estava no caminho errado, envolvido com pessoas erradas. Foi quando minha mãe me inscreveu à força na oficina do Grafite que Transforma. No começo, eu não queria ir, mas ela insistiu", relembra Lucas.</p>
                
                <p>Nas primeiras aulas, Lucas descobriu não apenas uma paixão, mas um talento natural para a arte. "Quando peguei o spray pela primeira vez, senti algo diferente. Era como se eu tivesse encontrado minha linguagem."</p>
                
                <h3>Profissão e Propósito</h3>
                <p>Hoje, Lucas trabalha como artista profissional, tendo criado murais em diversas cidades. Ele também voltou ao projeto, agora como instrutor voluntário, ajudando outros jovens a descobrirem o mesmo caminho que ele encontrou.</p>
                
                <p>"O grafite literalmente salvou minha vida. Agora eu quero devolver isso, ajudando outros jovens como eu", finaliza emocionado.</p>
            ''',
            'autor': autores[2],
            'categorias': [categorias[4]],
            'publicado': True,
            'destaque': False,
            'data_publicacao': timezone.now() - timedelta(days=30),
            'meta_description': 'Depoimento emocionante de ex-aluno sobre transformação através do grafite.',
            'meta_keywords': 'depoimento, transformação, jovem, grafite, superação'
        },
        {
            'titulo': 'Rascunho: Próxima Oficina em Planejamento',
            'subtitulo': 'Novidades em breve!',
            'resumo': 'Estamos planejando uma nova oficina especial. Aguardem mais detalhes!',
            'conteudo': '<p>Conteúdo em desenvolvimento...</p>',
            'autor': autores[0],
            'categorias': [categorias[0]],
            'publicado': False,  # Rascunho - não aparecerá na API
            'destaque': False,
            'data_publicacao': None,
            'meta_description': '',
            'meta_keywords': ''
        },
    ]
    
    noticias = []
    for data in noticias_data:
        categorias_temp = data.pop('categorias')
        noticia, created = Noticia.objects.get_or_create(
            titulo=data['titulo'],
            defaults=data
        )
        
        if created:
            noticia.categorias.set(categorias_temp)
            print(f"  ✓ Notícia criada: {noticia.titulo}")
        else:
            print(f"  - Notícia já existe: {noticia.titulo}")
        
        noticias.append(noticia)
    
    return noticias


def criar_comentarios(noticias):
    """Criar comentários de exemplo"""
    print("\nCriando comentários...")
    
    comentarios_data = [
        {
            'noticia': noticias[0],
            'nome': 'Pedro Oliveira',
            'email': 'pedro@example.com',
            'comentario': 'Que iniciativa incrível! Parabéns a todos os envolvidos. A arte realmente tem o poder de transformar vidas.',
            'aprovado': True
        },
        {
            'noticia': noticias[0],
            'nome': 'Carla Santos',
            'email': 'carla@example.com',
            'comentario': 'Meu filho participou dessa oficina e adorou! Ele não para de falar sobre a experiência. Muito obrigada!',
            'aprovado': True
        },
        {
            'noticia': noticias[0],
            'nome': 'Spam Bot',
            'email': 'spam@spam.com',
            'comentario': 'Compre produtos baratos aqui!!!',
            'aprovado': False  # Comentário não aprovado
        },
        {
            'noticia': noticias[1],
            'nome': 'Roberto Lima',
            'email': 'roberto@example.com',
            'comentario': 'O mural ficou maravilhoso! Já visitei 3 vezes e cada vez me impressiono mais. Curitiba precisa de mais arte assim.',
            'aprovado': True
        },
        {
            'noticia': noticias[1],
            'nome': 'Julia Costa',
            'email': 'julia@example.com',
            'comentario': 'Lindíssimo! Tirei várias fotos e postei nas redes sociais. Arte transforma espaços!',
            'aprovado': True
        },
        {
            'noticia': noticias[2],
            'nome': 'Marcos Ferreira',
            'email': 'marcos@example.com',
            'comentario': 'Que legal essa parceria! Empresas deveriam apoiar mais projetos assim. Parabéns à Empresa Y!',
            'aprovado': True
        },
        {
            'noticia': noticias[3],
            'nome': 'Amanda Silva',
            'email': 'amanda@example.com',
            'comentario': 'História inspiradora! Lucas é um exemplo para todos nós. Continuem com esse trabalho incrível!',
            'aprovado': True
        },
        {
            'noticia': noticias[3],
            'nome': 'Rafael Souza',
            'email': 'rafael@example.com',
            'comentario': 'Emocionante demais! A arte salva vidas mesmo.',
            'aprovado': True
        },
    ]
    
    for data in comentarios_data:
        comentario, created = Comentario.objects.get_or_create(
            noticia=data['noticia'],
            email=data['email'],
            defaults=data
        )
        
        if created:
            status = "aprovado" if comentario.aprovado else "pendente"
            print(f"  ✓ Comentário criado ({status}): {comentario.nome}")
        else:
            print(f"  - Comentário já existe: {comentario.nome}")


def main():
    print("=" * 60)
    print("  POPULANDO BANCO DE DADOS - GRAFITE QUE TRANSFORMA")
    print("=" * 60)
    print()
    
    autores = criar_autores()
    categorias = criar_categorias()
    noticias = criar_noticias(autores, categorias)
    criar_comentarios(noticias)
    
    print()
    print("=" * 60)
    print("  ✓ BANCO DE DADOS POPULADO COM SUCESSO!")
    print("=" * 60)
    print()
    print("Resumo:")
    print(f"  • {Autor.objects.count()} autores")
    print(f"  • {Categoria.objects.count()} categorias")
    print(f"  • {Noticia.objects.filter(publicado=True).count()} notícias publicadas")
    print(f"  • {Noticia.objects.filter(publicado=False).count()} rascunhos")
    print(f"  • {Comentario.objects.filter(aprovado=True).count()} comentários aprovados")
    print(f"  • {Comentario.objects.filter(aprovado=False).count()} comentários pendentes")
    print()


if __name__ == '__main__':
    main()
