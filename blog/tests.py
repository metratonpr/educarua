from django.test import TestCase
from django.utils import timezone
from .models import Autor, Categoria, Noticia, Comentario


class AutorModelTest(TestCase):
    def setUp(self):
        self.autor = Autor.objects.create(
            nome='Test Autor',
            email='test@example.com',
            bio='Bio de teste',
            ativo=True
        )

    def test_autor_creation(self):
        """Testa se o autor foi criado corretamente"""
        self.assertEqual(self.autor.nome, 'Test Autor')
        self.assertEqual(self.autor.email, 'test@example.com')
        self.assertTrue(self.autor.ativo)

    def test_autor_str(self):
        """Testa o método __str__ do autor"""
        self.assertEqual(str(self.autor), 'Test Autor')


class CategoriaModelTest(TestCase):
    def setUp(self):
        self.categoria = Categoria.objects.create(
            nome='Test Categoria',
            descricao='Descrição de teste',
            cor='#8A2BE2',
            ativa=True
        )

    def test_categoria_creation(self):
        """Testa se a categoria foi criada corretamente"""
        self.assertEqual(self.categoria.nome, 'Test Categoria')
        self.assertTrue(self.categoria.ativa)

    def test_categoria_slug_auto_generation(self):
        """Testa se o slug é gerado automaticamente"""
        self.assertEqual(self.categoria.slug, 'test-categoria')

    def test_categoria_str(self):
        """Testa o método __str__ da categoria"""
        self.assertEqual(str(self.categoria), 'Test Categoria')


class NoticiaModelTest(TestCase):
    def setUp(self):
        self.autor = Autor.objects.create(
            nome='Test Autor',
            email='test@example.com',
            ativo=True
        )
        self.categoria = Categoria.objects.create(
            nome='Test Categoria',
            ativa=True
        )
        self.noticia = Noticia.objects.create(
            titulo='Test Noticia',
            subtitulo='Subtitulo de teste',
            conteudo='Conteúdo de teste',
            resumo='Resumo de teste',
            autor=self.autor,
            publicado=True,
            destaque=True
        )
        self.noticia.categorias.add(self.categoria)

    def test_noticia_creation(self):
        """Testa se a notícia foi criada corretamente"""
        self.assertEqual(self.noticia.titulo, 'Test Noticia')
        self.assertTrue(self.noticia.publicado)
        self.assertTrue(self.noticia.destaque)

    def test_noticia_slug_auto_generation(self):
        """Testa se o slug é gerado automaticamente"""
        self.assertEqual(self.noticia.slug, 'test-noticia')

    def test_noticia_data_publicacao_auto_set(self):
        """Testa se a data de publicação é definida automaticamente"""
        self.assertIsNotNone(self.noticia.data_publicacao)

    def test_incrementar_visualizacoes(self):
        """Testa o método de incrementar visualizações"""
        inicial = self.noticia.visualizacoes
        self.noticia.incrementar_visualizacoes()
        self.assertEqual(self.noticia.visualizacoes, inicial + 1)

    def test_noticia_str(self):
        """Testa o método __str__ da notícia"""
        self.assertEqual(str(self.noticia), 'Test Noticia')


class ComentarioModelTest(TestCase):
    def setUp(self):
        self.autor = Autor.objects.create(
            nome='Test Autor',
            email='test@example.com',
            ativo=True
        )
        self.noticia = Noticia.objects.create(
            titulo='Test Noticia',
            conteudo='Conteúdo de teste',
            resumo='Resumo de teste',
            autor=self.autor,
            publicado=True
        )
        self.comentario = Comentario.objects.create(
            noticia=self.noticia,
            nome='Test User',
            email='user@example.com',
            comentario='Comentário de teste',
            aprovado=False
        )

    def test_comentario_creation(self):
        """Testa se o comentário foi criado corretamente"""
        self.assertEqual(self.comentario.nome, 'Test User')
        self.assertFalse(self.comentario.aprovado)

    def test_aprovar_comentario(self):
        """Testa o método de aprovar comentário"""
        self.comentario.aprovar()
        self.assertTrue(self.comentario.aprovado)

    def test_reprovar_comentario(self):
        """Testa o método de reprovar comentário"""
        self.comentario.aprovar()
        self.comentario.reprovar()
        self.assertFalse(self.comentario.aprovado)

    def test_comentario_str(self):
        """Testa o método __str__ do comentário"""
        expected = f"Comentário de Test User em Test Noticia"
        self.assertEqual(str(self.comentario), expected)


class NoticiaAPITest(TestCase):
    def setUp(self):
        self.autor = Autor.objects.create(
            nome='Test Autor',
            email='test@example.com',
            ativo=True
        )
        self.noticia_publicada = Noticia.objects.create(
            titulo='Noticia Publicada',
            conteudo='Conteúdo',
            resumo='Resumo',
            autor=self.autor,
            publicado=True
        )
        self.noticia_rascunho = Noticia.objects.create(
            titulo='Noticia Rascunho',
            conteudo='Conteúdo',
            resumo='Resumo',
            autor=self.autor,
            publicado=False
        )

    def test_listar_apenas_noticias_publicadas(self):
        """Testa se apenas notícias publicadas são retornadas"""
        from django.urls import reverse
        url = reverse('noticia-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, 200)
        # Verifica se apenas a notícia publicada está na resposta
        data = response.json()
        self.assertEqual(data['count'], 1)

    def test_adicionar_comentario(self):
        """Testa adição de comentário via API"""
        from django.urls import reverse
        url = reverse('noticia-comentar', kwargs={'slug': self.noticia_publicada.slug})
        
        comentario_data = {
            'nome': 'Test User',
            'email': 'test@example.com',
            'comentario': 'Ótima notícia!'
        }
        
        response = self.client.post(
            url,
            data=comentario_data,
            content_type='application/json'
        )
        
        self.assertEqual(response.status_code, 201)
        self.assertEqual(Comentario.objects.count(), 1)
        
        # Verifica se o comentário foi criado como não aprovado
        comentario = Comentario.objects.first()
        self.assertFalse(comentario.aprovado)
