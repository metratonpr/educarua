"""
Script para popular as novas tabelas: Galeria, Oficina e Depoimento
Execute: python manage.py shell < populate_content.py
ou: python populate_content.py
"""

import os
import django
from datetime import datetime, timedelta

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from blog.models import Galeria, Oficina, Depoimento
from django.utils import timezone

def criar_galeria():
    """Criar obras para a galeria"""
    print("Criando obras da galeria...")
    
    obras = [
        {
            'titulo': 'Mural Esperança',
            'artista': 'Ana Paula',
            'local': 'Comunidade do Sol Nascente',
            'imagem_alt': 'Mural Esperança na Comunidade do Sol Nascente - Transformação de muro desgastado em arte vibrante com cores vivas',
            'descricao_antes': 'Muro desgastado e sem vida.',
            'descricao_depois': 'Uma explosão de cores e alegria que revitalizou a praça local. Moradores relatam um aumento no senso de pertencimento e cuidado com o espaço.',
            'citacao': '"O mural trouxe uma nova energia para nosso bairro. É incrível como a arte pode mudar tudo!" - Dona Maria, moradora.',
            'ativo': True,
            'ordem': 1,
            'data_criacao': timezone.now().date() - timedelta(days=90)
        },
        {
            'titulo': 'Arte e Identidade',
            'artista': 'Coletivo Mãos Livres',
            'local': 'Centro Comunitário Vila Nova',
            'imagem_alt': 'Mural Arte e Identidade no Centro Comunitário Vila Nova - Grafite celebrando diversidade cultural da comunidade',
            'descricao_antes': 'Parede pichada e esquecida.',
            'descricao_depois': 'Um grafite vibrante que celebra a diversidade cultural da comunidade e se tornou um ponto de encontro para jovens.',
            'citacao': '"Nossos jovens se identificam muito com essa arte. É a cara da nossa comunidade!" - João Silva, líder comunitário.',
            'ativo': True,
            'ordem': 2,
            'data_criacao': timezone.now().date() - timedelta(days=60)
        },
        {
            'titulo': 'Sonhos Urbanos',
            'artista': 'Lucas V. (ex-aluno do projeto)',
            'local': 'Escola Municipal Futuro Brilhante',
            'imagem_alt': 'Mural Sonhos Urbanos na Escola Municipal Futuro Brilhante - Arte inspiradora criada por ex-aluno do projeto',
            'descricao_antes': 'Fachada sem expressão.',
            'descricao_depois': 'Um mural inspirador com elementos que representam o futuro e os sonhos das crianças da escola, criado por um ex-participante das oficinas.',
            'citacao': '"Ver o Lucas, que começou aqui, criando uma obra tão linda para a escola é a prova de que nosso trabalho vale a pena." - Professora Helena.',
            'ativo': True,
            'ordem': 3,
            'data_criacao': timezone.now().date() - timedelta(days=30)
        },
    ]
    
    for obra_data in obras:
        obra, created = Galeria.objects.get_or_create(
            titulo=obra_data['titulo'],
            defaults=obra_data
        )
        if created:
            print(f"✓ Obra criada: {obra.titulo}")
        else:
            print(f"○ Obra já existe: {obra.titulo}")


def criar_oficinas():
    """Criar oficinas/atividades"""
    print("\nCriando oficinas...")
    
    agora = timezone.now()
    
    oficinas = [
        {
            'titulo': 'Oficina de Grafite Básico',
            'descricao': 'Aprenda as técnicas fundamentais do grafite, desde o manuseio dos sprays até a criação de letras e personagens. Ideal para iniciantes.',
            'data_hora': agora + timedelta(days=15, hours=14),
            'duracao_horas': 3,
            'local': 'Centro Cultural do Bairro Feliz',
            'publico_alvo': 'Jovens de 12 a 18 anos',
            'vagas_total': 30,
            'vagas_ocupadas': 12,
            'ativa': True,
            'inscricoes_abertas': True
        },
        {
            'titulo': 'Workshop de Stencil Art',
            'descricao': 'Explore a arte do stencil, criando suas próprias matrizes e aplicando-as em diferentes superfícies. Desenvolvimento da criatividade e precisão.',
            'data_hora': agora + timedelta(days=22, hours=9),
            'duracao_horas': 3,
            'local': 'Praça da Harmonia',
            'publico_alvo': 'Jovens de 15 a 22 anos',
            'vagas_total': 20,
            'vagas_ocupadas': 5,
            'ativa': True,
            'inscricoes_abertas': True
        },
        {
            'titulo': 'Introdução à Arte Urbana',
            'descricao': 'Um panorama sobre a história e os diferentes estilos da arte de rua, com discussões e atividades práticas de desenho e planejamento de murais.',
            'data_hora': agora + timedelta(days=36, hours=10),
            'duracao_horas': 3,
            'local': 'Casa da Juventude',
            'publico_alvo': 'Jovens a partir de 14 anos',
            'vagas_total': 25,
            'vagas_ocupadas': 0,
            'ativa': True,
            'inscricoes_abertas': True
        },
        {
            'titulo': 'Técnicas Avançadas de Sombreamento',
            'descricao': 'Para quem já tem experiência com grafite e quer aprimorar suas técnicas de sombreamento e profundidade nas obras.',
            'data_hora': agora + timedelta(days=50, hours=14),
            'duracao_horas': 4,
            'local': 'Ateliê Grafite Livre',
            'publico_alvo': 'Jovens com experiência prévia em grafite',
            'vagas_total': 15,
            'vagas_ocupadas': 8,
            'ativa': True,
            'inscricoes_abertas': True
        },
    ]
    
    for oficina_data in oficinas:
        oficina, created = Oficina.objects.get_or_create(
            titulo=oficina_data['titulo'],
            defaults=oficina_data
        )
        if created:
            print(f"✓ Oficina criada: {oficina.titulo}")
        else:
            print(f"○ Oficina já existe: {oficina.titulo}")


def criar_depoimentos():
    """Criar depoimentos"""
    print("\nCriando depoimentos...")
    
    depoimentos = [
        {
            'nome': 'Ana Clara',
            'tipo': 'participante',
            'complemento': '17 anos',
            'depoimento': 'Participar do "Grafite que Transforma" mudou minha vida. Encontrei uma paixão e um caminho que nunca imaginei. Hoje me sinto mais confiante e tenho planos para o futuro com a arte.',
            'aprovado': True,
            'destaque': True,
            'ordem': 1
        },
        {
            'nome': 'Carlos Eduardo',
            'tipo': 'morador',
            'complemento': 'Morador',
            'depoimento': 'Ver a transformação dos muros e a alegria das crianças que veem a arte sendo feita é indescritível. O projeto trouxe mais cor e esperança para nossa comunidade.',
            'aprovado': True,
            'destaque': True,
            'ordem': 2
        },
        {
            'nome': 'ONG Caminhos Futuros',
            'tipo': 'parceiro',
            'complemento': '',
            'depoimento': 'A parceria com o "Grafite que Transforma" tem sido fundamental para o nosso trabalho com jovens. É um projeto sério, com impacto real e que realmente muda a perspectiva de muita gente.',
            'aprovado': True,
            'destaque': True,
            'ordem': 3
        },
        {
            'nome': 'Mariana Santos',
            'tipo': 'participante',
            'complemento': '19 anos',
            'depoimento': 'Comecei nas oficinas sem saber nada de arte. Hoje já participei de três murais e estou pensando em fazer faculdade de artes visuais. Muito obrigada por acreditarem em mim!',
            'aprovado': True,
            'destaque': False,
            'ordem': 4
        },
        {
            'nome': 'Pedro Oliveira',
            'tipo': 'voluntario',
            'complemento': 'Voluntário desde 2023',
            'depoimento': 'Ser voluntário nesse projeto é uma das experiências mais gratificantes da minha vida. Ver os jovens se descobrindo através da arte não tem preço.',
            'aprovado': True,
            'destaque': False,
            'ordem': 5
        },
        {
            'nome': 'Fernanda Lima',
            'tipo': 'morador',
            'complemento': 'Comerciante local',
            'depoimento': 'Desde que fizeram o mural na nossa rua, o movimento no comércio aumentou. As pessoas param para tirar foto, a rua ficou mais bonita e segura.',
            'aprovado': True,
            'destaque': False,
            'ordem': 6
        },
    ]
    
    for depoimento_data in depoimentos:
        depoimento, created = Depoimento.objects.get_or_create(
            nome=depoimento_data['nome'],
            defaults=depoimento_data
        )
        if created:
            print(f"✓ Depoimento criado: {depoimento.nome}")
        else:
            print(f"○ Depoimento já existe: {depoimento.nome}")


def main():
    print("=" * 60)
    print("POPULANDO NOVO CONTEÚDO DO EDUCA-RUA")
    print("=" * 60)
    
    criar_galeria()
    criar_oficinas()
    criar_depoimentos()
    
    print("\n" + "=" * 60)
    print("RESUMO:")
    print(f"Galeria: {Galeria.objects.count()} obras")
    print(f"Oficinas: {Oficina.objects.count()} oficinas")
    print(f"Depoimentos: {Depoimento.objects.count()} depoimentos")
    print("=" * 60)
    print("\n✓ População completa!")
    print("\nAcesse:")
    print("  - Galeria: http://127.0.0.1:8000/api/galeria/")
    print("  - Oficinas: http://127.0.0.1:8000/api/oficinas/")
    print("  - Depoimentos: http://127.0.0.1:8000/api/depoimentos/")
    print("  - Admin: http://127.0.0.1:8000/admin/")


if __name__ == '__main__':
    main()
