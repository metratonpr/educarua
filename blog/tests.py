import shutil
import tempfile
from datetime import timedelta

from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from django.utils import timezone
from rest_framework.test import APIClient

from .models import Autor, Categoria, Comentario, Depoimento, Galeria, Noticia, Oficina


class AutorModelTest(TestCase):
    def setUp(self):
        self.autor = Autor.objects.create(
            nome='Test Autor',
            email='test@example.com',
            bio='Bio de teste',
            ativo=True,
        )

    def test_autor_creation(self):
        self.assertEqual(self.autor.nome, 'Test Autor')
        self.assertEqual(self.autor.email, 'test@example.com')
        self.assertTrue(self.autor.ativo)

    def test_autor_str(self):
        self.assertEqual(str(self.autor), 'Test Autor')


class CategoriaModelTest(TestCase):
    def setUp(self):
        self.categoria = Categoria.objects.create(
            nome='Test Categoria',
            descricao='Descricao de teste',
            cor='#8A2BE2',
            ativa=True,
        )

    def test_categoria_creation(self):
        self.assertEqual(self.categoria.nome, 'Test Categoria')
        self.assertTrue(self.categoria.ativa)

    def test_categoria_slug_auto_generation(self):
        self.assertEqual(self.categoria.slug, 'test-categoria')

    def test_categoria_str(self):
        self.assertEqual(str(self.categoria), 'Test Categoria')


class NoticiaModelTest(TestCase):
    def setUp(self):
        self.autor = Autor.objects.create(
            nome='Test Autor',
            email='autor@example.com',
            ativo=True,
        )
        self.categoria = Categoria.objects.create(
            nome='Test Categoria',
            ativa=True,
        )
        self.noticia = Noticia.objects.create(
            titulo='Test Noticia',
            subtitulo='Subtitulo de teste',
            conteudo='Conteudo de teste',
            resumo='Resumo de teste',
            autor=self.autor,
            publicado=True,
            destaque=True,
        )
        self.noticia.categorias.add(self.categoria)

    def test_noticia_creation(self):
        self.assertEqual(self.noticia.titulo, 'Test Noticia')
        self.assertTrue(self.noticia.publicado)
        self.assertTrue(self.noticia.destaque)

    def test_noticia_slug_auto_generation(self):
        self.assertEqual(self.noticia.slug, 'test-noticia')

    def test_noticia_data_publicacao_auto_set(self):
        self.assertIsNotNone(self.noticia.data_publicacao)

    def test_incrementar_visualizacoes(self):
        inicial = self.noticia.visualizacoes
        self.noticia.incrementar_visualizacoes()
        self.assertEqual(self.noticia.visualizacoes, inicial + 1)

    def test_noticia_str(self):
        self.assertEqual(str(self.noticia), 'Test Noticia')


class ComentarioModelTest(TestCase):
    def setUp(self):
        self.autor = Autor.objects.create(
            nome='Test Autor',
            email='autor@example.com',
            ativo=True,
        )
        self.noticia = Noticia.objects.create(
            titulo='Test Noticia',
            conteudo='Conteudo de teste',
            resumo='Resumo de teste',
            autor=self.autor,
            publicado=True,
        )
        self.comentario = Comentario.objects.create(
            noticia=self.noticia,
            nome='Test User',
            email='user@example.com',
            comentario='Comentario de teste',
            aprovado=False,
        )

    def test_comentario_creation(self):
        self.assertEqual(self.comentario.nome, 'Test User')
        self.assertFalse(self.comentario.aprovado)

    def test_aprovar_comentario(self):
        self.comentario.aprovar()
        self.assertTrue(self.comentario.aprovado)

    def test_reprovar_comentario(self):
        self.comentario.aprovar()
        self.comentario.reprovar()
        self.assertFalse(self.comentario.aprovado)

    def test_comentario_str(self):
        esperado = 'Comentário de Test User em Test Noticia'
        self.assertEqual(str(self.comentario), esperado)


class NoticiaAPITest(TestCase):
    def setUp(self):
        self.autor = Autor.objects.create(
            nome='Test Autor',
            email='autor@example.com',
            ativo=True,
        )
        self.noticia_publicada = Noticia.objects.create(
            titulo='Noticia Publicada',
            conteudo='Conteudo',
            resumo='Resumo',
            autor=self.autor,
            publicado=True,
        )
        self.noticia_rascunho = Noticia.objects.create(
            titulo='Noticia Rascunho',
            conteudo='Conteudo',
            resumo='Resumo',
            autor=self.autor,
            publicado=False,
        )

    def test_listar_apenas_noticias_publicadas(self):
        url = reverse('noticia-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data['count'], 1)

    def test_adicionar_comentario(self):
        url = reverse('noticia-comentar', kwargs={'slug': self.noticia_publicada.slug})
        comentario_data = {
            'nome': 'Test User',
            'email': 'test@example.com',
            'comentario': 'Otima noticia!',
        }
        client = APIClient()
        response = client.post(url, comentario_data, format='json')
        self.assertEqual(response.status_code, 201, response.data)
        self.assertEqual(Comentario.objects.count(), 1)
        comentario = Comentario.objects.first()
        self.assertFalse(comentario.aprovado)


class HomeViewContextTest(TestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._temp_media_dir = tempfile.mkdtemp()
        cls._override = override_settings(MEDIA_ROOT=cls._temp_media_dir)
        cls._override.enable()

    @classmethod
    def tearDownClass(cls):
        cls._override.disable()
        shutil.rmtree(cls._temp_media_dir, ignore_errors=True)
        super().tearDownClass()

    def setUp(self):
        self.autor = Autor.objects.create(
            nome='Autora Principal',
            email='autora@example.com',
            ativo=True,
        )
        self.categoria = Categoria.objects.create(
            nome='Impacto Social',
            descricao='Projetos e acoes nas comunidades',
            cor='#8A2BE2',
            ativa=True,
        )
        self.noticia = Noticia.objects.create(
            titulo='Primeira Noticia',
            conteudo='Conteudo completo da noticia',
            resumo='Resumo da noticia',
            autor=self.autor,
            publicado=True,
            destaque=True,
        )
        self.noticia.categorias.add(self.categoria)

        imagem_fake = SimpleUploadedFile('galeria.jpg', b'fake-image-content', content_type='image/jpeg')
        self.galeria = Galeria.objects.create(
            titulo='Mural Comunitario',
            imagem=imagem_fake,
            imagem_alt='Foto do mural comunitario',
            artista='Coletivo Grafiteiros',
            local='Praca Central',
            descricao_antes='Espaco cinza e degradado.',
            descricao_depois='Mural colorido revitalizando a area.',
            ativo=True,
        )

        data_futura = timezone.now() + timedelta(days=7)
        self.oficina = Oficina.objects.create(
            titulo='Oficina de Tecnicas',
            descricao='Aprenda tecnicas de grafite com artistas experientes.',
            data_hora=data_futura,
            duracao_horas=3,
            local='Sede do Projeto',
            publico_alvo='Jovens a partir de 12 anos',
            vagas_total=20,
            vagas_ocupadas=5,
            ativa=True,
            inscricoes_abertas=True,
        )

        self.depoimento = Depoimento.objects.create(
            nome='Maria participante',
            tipo='participante',
            complemento='16 anos',
            depoimento='Aprendi a me expressar atraves do grafite.',
            aprovado=True,
            destaque=True,
        )

    def test_home_view_context_contains_dynamic_content(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertIn(self.noticia, list(response.context['noticias']))
        self.assertIn(self.galeria, list(response.context['galeria']))
        self.assertIn(self.oficina, list(response.context['oficinas']))
        self.assertIn(self.depoimento, list(response.context['depoimentos']))
        self.assertGreaterEqual(len(response.context['stats']), 1)
        self.assertContains(response, self.noticia.titulo)
        self.assertContains(response, self.oficina.titulo)
        self.assertContains(response, self.depoimento.nome)
