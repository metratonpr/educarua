# 🔗 Integração Frontend + Backend

Guia para integrar o backend Django com o site HTML existente.

---

## 📋 Visão Geral

O backend fornece uma API REST que substitui as notícias estáticas do `index.html` por conteúdo dinâmico gerenciado pelo admin Django.

---

## 🎯 Endpoints Necessários

### 1. Listar Notícias (Seção Blog)
**Endpoint:** `GET /api/noticias/?page_size=3`

**Onde usar:** Seção `#blog` do `index.html`

**Resposta:**
```json
{
  "count": 3,
  "results": [
    {
      "id": 1,
      "titulo": "Nova Oficina de Grafite...",
      "slug": "nova-oficina-grafite",
      "resumo": "A mais recente oficina...",
      "imagem_url": "http://localhost:8000/media/noticias/oficina.jpg",
      "imagem_alt": "Oficina de grafite",
      "autor": {
        "nome": "Maria Silva",
        "bio": "Coordenadora do projeto"
      },
      "categorias": [
        {"nome": "Oficinas", "cor": "#8A2BE2"}
      ],
      "data_publicacao": "2025-11-10T14:00:00Z"
    }
  ]
}
```

### 2. Detalhes da Notícia (Página Individual)
**Endpoint:** `GET /api/noticias/{slug}/`

**Resposta completa com:**
- Conteúdo HTML completo
- Comentários aprovados
- Dados do autor
- Categorias

### 3. Adicionar Comentário
**Endpoint:** `POST /api/noticias/{slug}/comentar/`

**Body:**
```json
{
  "nome": "João Silva",
  "email": "joao@example.com",
  "comentario": "Excelente iniciativa!"
}
```

---

## 💻 Código de Integração

### 1. Modificar Seção de Blog (`index.html`)

Substitua o HTML estático por este código JavaScript:

```html
<section id="blog" class="section-padding">
    <div class="container">
        <h2>Blog e Notícias</h2>
        <div id="blog-grid" class="blog-grid">
            <!-- Notícias serão carregadas aqui -->
            <div class="loading">Carregando notícias...</div>
        </div>
        <a href="blog.html" class="btn primary view-all">Ver Todas as Notícias</a>
    </div>
</section>

<script>
// Configuração da API
const API_URL = 'http://localhost:8000/api';

// Carregar notícias ao carregar a página
document.addEventListener('DOMContentLoaded', () => {
    carregarNoticias();
});

async function carregarNoticias() {
    try {
        const response = await fetch(`${API_URL}/noticias/?page_size=3&ordering=-data_publicacao`);
        const data = await response.json();
        
        const blogGrid = document.getElementById('blog-grid');
        blogGrid.innerHTML = ''; // Limpar loading
        
        if (data.results.length === 0) {
            blogGrid.innerHTML = '<p>Nenhuma notícia publicada ainda.</p>';
            return;
        }
        
        data.results.forEach(noticia => {
            const article = criarCardNoticia(noticia);
            blogGrid.appendChild(article);
        });
        
    } catch (error) {
        console.error('Erro ao carregar notícias:', error);
        document.getElementById('blog-grid').innerHTML = 
            '<p>Erro ao carregar notícias. Tente novamente mais tarde.</p>';
    }
}

function criarCardNoticia(noticia) {
    const article = document.createElement('article');
    article.className = 'blog-post-card';
    
    // Formatar data
    const data = new Date(noticia.data_publicacao);
    const dataFormatada = data.toLocaleDateString('pt-BR', {
        day: '2-digit',
        month: 'long',
        year: 'numeric'
    });
    
    // Imagem (usar placeholder se não houver imagem)
    const imagemUrl = noticia.imagem_url || 'imagens/placeholder-blog.jpg';
    
    article.innerHTML = `
        <img src="${imagemUrl}" 
             alt="${noticia.imagem_alt || noticia.titulo}"
             loading="lazy"
             onerror="this.src='imagens/placeholder-blog.jpg'">
        <h3>${noticia.titulo}</h3>
        <p class="post-meta">${dataFormatada} | Por ${noticia.autor.nome}</p>
        <p>${noticia.resumo}</p>
        <a href="noticia.html?slug=${noticia.slug}" class="read-more">Leia Mais</a>
    `;
    
    return article;
}
</script>
```

### 2. Criar Página de Notícia Individual (`noticia.html`)

Crie um novo arquivo `noticia.html` na raiz do projeto:

```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title id="page-title">Notícia - Grafite que Transforma</title>
    <link rel="stylesheet" href="style.css">
    <link href="https://fonts.googleapis.com/css2?family=Permanent+Marker&family=Montserrat:wght@400;700&display=swap" rel="stylesheet">
</head>
<body>
    <header>
        <div class="container">
            <div class="logo">
                <h1><a href="index.html" style="color: white;">Grafite que Transforma</a></h1>
            </div>
            <nav>
                <ul class="nav-list">
                    <li><a href="index.html#home">Home</a></li>
                    <li><a href="index.html#blog">Blog</a></li>
                    <li><a href="index.html#contato">Contato</a></li>
                </ul>
            </nav>
        </div>
    </header>

    <main class="noticia-page">
        <div class="container">
            <!-- Loading -->
            <div id="loading" class="loading-container">
                <p>Carregando notícia...</p>
            </div>

            <!-- Conteúdo da Notícia -->
            <article id="noticia-content" class="noticia-content" style="display: none;">
                <!-- Conteúdo será inserido aqui -->
            </article>

            <!-- Comentários -->
            <section id="comentarios-section" class="comentarios-section" style="display: none;">
                <h3>Comentários (<span id="total-comentarios">0</span>)</h3>
                
                <div id="lista-comentarios" class="lista-comentarios">
                    <!-- Comentários serão listados aqui -->
                </div>

                <div class="form-comentario">
                    <h4>Deixe seu comentário</h4>
                    <form id="form-comentario">
                        <input type="text" name="nome" placeholder="Seu Nome" required>
                        <input type="email" name="email" placeholder="Seu E-mail" required>
                        <textarea name="comentario" placeholder="Seu Comentário" rows="4" required></textarea>
                        <button type="submit" class="btn primary">Enviar Comentário</button>
                    </form>
                </div>
            </section>
        </div>
    </main>

    <footer>
        <div class="container">
            <p>&copy; 2025 Grafite que Transforma. Todos os direitos reservados.</p>
        </div>
    </footer>

    <script>
        const API_URL = 'http://localhost:8000/api';
        
        // Obter slug da URL
        const urlParams = new URLSearchParams(window.location.search);
        const slug = urlParams.get('slug');

        if (!slug) {
            document.getElementById('loading').innerHTML = 
                '<p>Notícia não encontrada. <a href="index.html#blog">Voltar para o blog</a></p>';
        } else {
            carregarNoticia(slug);
        }

        async function carregarNoticia(slug) {
            try {
                const response = await fetch(`${API_URL}/noticias/${slug}/`);
                
                if (!response.ok) {
                    throw new Error('Notícia não encontrada');
                }
                
                const noticia = await response.json();
                exibirNoticia(noticia);
                exibirComentarios(noticia.comentarios_aprovados);
                configurarFormularioComentario(slug);
                
            } catch (error) {
                console.error('Erro:', error);
                document.getElementById('loading').innerHTML = 
                    '<p>Erro ao carregar notícia. <a href="index.html#blog">Voltar para o blog</a></p>';
            }
        }

        function exibirNoticia(noticia) {
            // Atualizar título da página
            document.getElementById('page-title').textContent = 
                `${noticia.titulo} - Grafite que Transforma`;
            
            // Formatar data
            const data = new Date(noticia.data_publicacao);
            const dataFormatada = data.toLocaleDateString('pt-BR', {
                day: '2-digit',
                month: 'long',
                year: 'numeric'
            });
            
            // Categorias
            const categoriasHTML = noticia.categorias.map(cat => 
                `<span class="categoria-badge" style="background-color: ${cat.cor}">${cat.nome}</span>`
            ).join(' ');
            
            // Montar HTML
            const content = document.getElementById('noticia-content');
            content.innerHTML = `
                ${noticia.imagem_destaque ? 
                    `<img src="${noticia.imagem_url}" alt="${noticia.imagem_alt}" class="noticia-imagem">` 
                    : ''}
                
                <div class="noticia-header">
                    <h1>${noticia.titulo}</h1>
                    ${noticia.subtitulo ? `<h2 class="subtitulo">${noticia.subtitulo}</h2>` : ''}
                    
                    <div class="noticia-meta">
                        <span class="autor">Por ${noticia.autor.nome}</span>
                        <span class="data">${dataFormatada}</span>
                        <span class="visualizacoes">${noticia.visualizacoes} visualizações</span>
                    </div>
                    
                    <div class="categorias">
                        ${categoriasHTML}
                    </div>
                </div>
                
                <div class="noticia-corpo">
                    ${noticia.conteudo}
                </div>
                
                <div class="noticia-footer">
                    <a href="index.html#blog" class="btn secondary">← Voltar para o Blog</a>
                </div>
            `;
            
            // Mostrar conteúdo
            document.getElementById('loading').style.display = 'none';
            content.style.display = 'block';
            document.getElementById('comentarios-section').style.display = 'block';
        }

        function exibirComentarios(comentarios) {
            const lista = document.getElementById('lista-comentarios');
            const total = document.getElementById('total-comentarios');
            
            total.textContent = comentarios.length;
            
            if (comentarios.length === 0) {
                lista.innerHTML = '<p class="sem-comentarios">Nenhum comentário ainda. Seja o primeiro!</p>';
                return;
            }
            
            lista.innerHTML = comentarios.map(comentario => {
                const data = new Date(comentario.criado_em);
                const dataFormatada = data.toLocaleDateString('pt-BR');
                
                return `
                    <div class="comentario-card">
                        <div class="comentario-header">
                            <strong>${comentario.nome}</strong>
                            <span class="comentario-data">${dataFormatada}</span>
                        </div>
                        <p>${comentario.comentario}</p>
                    </div>
                `;
            }).join('');
        }

        function configurarFormularioComentario(slug) {
            const form = document.getElementById('form-comentario');
            
            form.addEventListener('submit', async (e) => {
                e.preventDefault();
                
                const formData = new FormData(form);
                const data = {
                    nome: formData.get('nome'),
                    email: formData.get('email'),
                    comentario: formData.get('comentario')
                };
                
                const button = form.querySelector('button[type="submit"]');
                button.disabled = true;
                button.textContent = 'Enviando...';
                
                try {
                    const response = await fetch(`${API_URL}/noticias/${slug}/comentar/`, {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json',
                        },
                        body: JSON.stringify(data)
                    });
                    
                    const result = await response.json();
                    
                    if (response.ok) {
                        alert(result.message || 'Comentário enviado com sucesso! Aguarde aprovação.');
                        form.reset();
                    } else {
                        alert('Erro ao enviar comentário. Verifique os dados e tente novamente.');
                    }
                    
                } catch (error) {
                    console.error('Erro:', error);
                    alert('Erro ao enviar comentário. Tente novamente mais tarde.');
                } finally {
                    button.disabled = false;
                    button.textContent = 'Enviar Comentário';
                }
            });
        }
    </script>

    <style>
        .noticia-page {
            padding: 80px 0;
        }
        
        .loading-container {
            text-align: center;
            padding: 100px 0;
            font-size: 1.2em;
        }
        
        .noticia-content {
            max-width: 900px;
            margin: 0 auto;
        }
        
        .noticia-imagem {
            width: 100%;
            max-height: 500px;
            object-fit: cover;
            border-radius: 8px;
            margin-bottom: 30px;
        }
        
        .noticia-header {
            margin-bottom: 40px;
        }
        
        .noticia-header h1 {
            margin-bottom: 15px;
        }
        
        .subtitulo {
            color: #666;
            font-size: 1.3em;
            font-weight: 400;
            margin-bottom: 20px;
        }
        
        .noticia-meta {
            display: flex;
            gap: 20px;
            flex-wrap: wrap;
            color: #666;
            margin-bottom: 15px;
        }
        
        .categorias {
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
        }
        
        .categoria-badge {
            padding: 5px 15px;
            border-radius: 20px;
            color: white;
            font-size: 0.9em;
            font-weight: bold;
        }
        
        .noticia-corpo {
            line-height: 1.8;
            font-size: 1.1em;
        }
        
        .noticia-corpo h2 {
            margin-top: 40px;
            margin-bottom: 20px;
        }
        
        .noticia-corpo h3 {
            margin-top: 30px;
            margin-bottom: 15px;
        }
        
        .noticia-corpo p {
            margin-bottom: 20px;
        }
        
        .noticia-footer {
            margin-top: 50px;
            padding-top: 30px;
            border-top: 2px solid #e0e0e0;
        }
        
        .comentarios-section {
            max-width: 900px;
            margin: 50px auto 0;
            padding-top: 50px;
            border-top: 3px solid #e0e0e0;
        }
        
        .lista-comentarios {
            margin: 30px 0;
        }
        
        .comentario-card {
            background: #f8f8f8;
            padding: 20px;
            border-radius: 8px;
            margin-bottom: 20px;
        }
        
        .comentario-header {
            display: flex;
            justify-content: space-between;
            margin-bottom: 10px;
        }
        
        .comentario-data {
            color: #999;
            font-size: 0.9em;
        }
        
        .sem-comentarios {
            text-align: center;
            color: #999;
            font-style: italic;
            padding: 40px 0;
        }
        
        .form-comentario {
            background: #f8f8f8;
            padding: 30px;
            border-radius: 8px;
            margin-top: 40px;
        }
        
        .form-comentario h4 {
            margin-bottom: 20px;
        }
        
        .form-comentario form {
            display: flex;
            flex-direction: column;
            gap: 15px;
        }
        
        .form-comentario input,
        .form-comentario textarea {
            padding: 12px 15px;
            border: 1px solid #ccc;
            border-radius: 5px;
            font-family: 'Montserrat', sans-serif;
            font-size: 1em;
        }
        
        .form-comentario button {
            align-self: flex-start;
        }
    </style>
</body>
</html>
```

---

## 🎨 Adicionar Estilos no `style.css`

```css
/* Estilos para loading */
.loading {
    text-align: center;
    padding: 40px;
    color: #666;
    font-style: italic;
}

/* Estilos para cards de blog dinâmicos */
.blog-post-card img[onerror] {
    min-height: 200px;
    background-color: #f0f0f0;
}
```

---

## 🚀 Testando a Integração

### 1. Iniciar Backend
```powershell
cd backend
python manage.py runserver
```

### 2. Abrir Frontend
Abra `index.html` no navegador

### 3. Verificar
- Notícias devem carregar automaticamente na seção Blog
- Clicar em "Leia Mais" abre a página completa
- Formulário de comentário funciona

---

## ⚠️ CORS - Ajuste para Produção

No `settings.py`, ajuste para o domínio real:

```python
CORS_ALLOWED_ORIGINS = [
    "https://seudominio.com",
    "https://www.seudominio.com",
]
```

---

## 📱 Melhorias Futuras

1. **Paginação**: Adicionar botão "Carregar Mais"
2. **Busca**: Implementar busca de notícias
3. **Filtro por Categoria**: Filtrar notícias por categoria
4. **Compartilhamento Social**: Botões de compartilhar
5. **Otimização**: Cache de notícias no localStorage

---

**Status**: ✅ Integração completa e funcional
