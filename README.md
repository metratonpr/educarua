# 🎨 Backend Django - Grafite que Transforma

Sistema de gerenciamento de blog/notícias com API REST para o projeto Grafite que Transforma.

---

## 📋 Funcionalidades

### ✅ Modelos Implementados

1. **Autor**
   - Nome, email, biografia e foto
   - Status ativo/inativo
   - Relacionamento com notícias

2. **Categoria**
   - Nome, slug, descrição e cor
   - Status ativa/inativa
   - Relacionamento many-to-many com notícias

3. **Notícia**
   - Título, slug, subtítulo, conteúdo (rich text)
   - Imagem de destaque com alt text
   - Autor e múltiplas categorias
   - **Boolean `publicado`** (controla visibilidade)
   - Boolean `destaque` (notícias destacadas)
   - Data de publicação
   - SEO (meta description, keywords)
   - Contador de visualizações
   - Relacionamento com comentários

4. **Comentário**
   - Nome, email, comentário
   - **Boolean `aprovado`** (moderação)
   - IP address (para moderação)
   - Relacionamento com notícia

---

## 🚀 Instalação e Configuração

### 1. Criar Ambiente Virtual

```powershell
# Windows PowerShell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1

# Se houver erro de execução de scripts
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 2. Instalar Dependências

```powershell
pip install -r requirements.txt
```

### 3. Configurar Variáveis de Ambiente

```powershell
# Copiar arquivo de exemplo
copy .env.example .env

# Editar .env com suas configurações
notepad .env
```

### 4. Executar Migrações

```powershell
python manage.py makemigrations
python manage.py migrate
```

### 5. Criar Superusuário

```powershell
python manage.py createsuperuser
```

### 6. Criar Diretórios de Mídia

```powershell
mkdir media, static, staticfiles
mkdir media\autores, media\noticias, media\uploads
```

### 7. Executar Servidor

```powershell
python manage.py runserver
```

Acesse:
- **Admin**: http://localhost:8000/admin/
- **API**: http://localhost:8000/api/

---

## 📡 Endpoints da API

### Autores
- `GET /api/autores/` - Lista autores ativos
- `GET /api/autores/{id}/` - Detalhes de um autor

### Categorias
- `GET /api/categorias/` - Lista categorias ativas
- `GET /api/categorias/{slug}/` - Detalhes de uma categoria

### Notícias
- `GET /api/noticias/` - Lista notícias publicadas
- `GET /api/noticias/{slug}/` - Detalhes de uma notícia (incrementa visualizações)
- `GET /api/noticias/destaques/` - Notícias em destaque (até 6)
- `GET /api/noticias/recentes/` - 10 notícias mais recentes
- `POST /api/noticias/{slug}/comentar/` - Adicionar comentário
- `GET /api/noticias/{slug}/comentarios/` - Listar comentários aprovados

**Filtros disponíveis:**
- `?categorias__slug=nome-categoria` - Filtrar por categoria
- `?autor__id=1` - Filtrar por autor
- `?destaque=true` - Apenas notícias em destaque
- `?search=termo` - Buscar em título, subtítulo, conteúdo

### Comentários
- `GET /api/comentarios/` - Lista comentários aprovados
- `GET /api/comentarios/{id}/` - Detalhes de um comentário
- `?noticia__slug=slug-da-noticia` - Filtrar por notícia

---

## 🔧 Painel Administrativo

### Funcionalidades do Admin

#### Autores
- Visualizar total de notícias por autor
- Filtrar por status ativo/inativo
- Buscar por nome e email

#### Categorias
- Preview visual da cor
- Contador de notícias publicadas
- Slug gerado automaticamente

#### Notícias
- **Editor de texto rico (CKEditor)** para conteúdo
- Upload de imagens inline
- Filtros por status, destaque, categorias, autor
- Ações em massa:
  - Publicar/despublicar notícias
  - Marcar/desmarcar como destaque
- Visualização de comentários inline
- Contador de visualizações
- SEO meta tags

#### Comentários
- **Moderação com aprovação**
- Status visual (aprovado/pendente)
- Filtrar por status e data
- Ações em massa:
  - Aprovar comentários
  - Reprovar comentários
- Captura automática de IP

---

## 📊 Exemplo de Uso da API

### Listar Notícias Publicadas

```javascript
fetch('http://localhost:8000/api/noticias/')
  .then(response => response.json())
  .then(data => console.log(data));
```

### Buscar Notícia por Slug

```javascript
fetch('http://localhost:8000/api/noticias/nova-oficina-grafite/')
  .then(response => response.json())
  .then(data => console.log(data));
```

### Adicionar Comentário

```javascript
fetch('http://localhost:8000/api/noticias/nova-oficina-grafite/comentar/', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    nome: 'João Silva',
    email: 'joao@example.com',
    comentario: 'Excelente iniciativa!'
  })
})
.then(response => response.json())
.then(data => console.log(data));
```

### Filtrar por Categoria

```javascript
fetch('http://localhost:8000/api/noticias/?categorias__slug=oficinas')
  .then(response => response.json())
  .then(data => console.log(data));
```

---

## 🎨 Integração com Frontend

### Exemplo: Listar Notícias no Site

```html
<div id="noticias-container"></div>

<script>
async function carregarNoticias() {
  try {
    const response = await fetch('http://localhost:8000/api/noticias/');
    const data = await response.json();
    
    const container = document.getElementById('noticias-container');
    
    data.results.forEach(noticia => {
      const article = document.createElement('article');
      article.className = 'blog-post-card';
      article.innerHTML = `
        <img src="${noticia.imagem_url || 'imagens/placeholder.jpg'}" 
             alt="${noticia.imagem_alt}">
        <h3>${noticia.titulo}</h3>
        <p class="post-meta">${new Date(noticia.data_publicacao).toLocaleDateString('pt-BR')} | 
           Por ${noticia.autor.nome}</p>
        <p>${noticia.resumo}</p>
        <a href="noticia.html?slug=${noticia.slug}" class="read-more">Leia Mais</a>
      `;
      container.appendChild(article);
    });
  } catch (error) {
    console.error('Erro ao carregar notícias:', error);
  }
}

carregarNoticias();
</script>
```

### Exemplo: Formulário de Comentário

```html
<form id="form-comentario">
  <input type="text" name="nome" placeholder="Seu Nome" required>
  <input type="email" name="email" placeholder="Seu E-mail" required>
  <textarea name="comentario" placeholder="Seu Comentário" required></textarea>
  <button type="submit">Enviar Comentário</button>
</form>

<script>
document.getElementById('form-comentario').addEventListener('submit', async (e) => {
  e.preventDefault();
  
  const formData = new FormData(e.target);
  const data = Object.fromEntries(formData);
  const slug = 'nova-oficina-grafite'; // Obter do URL
  
  try {
    const response = await fetch(`http://localhost:8000/api/noticias/${slug}/comentar/`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify(data)
    });
    
    const result = await response.json();
    alert(result.message);
    e.target.reset();
  } catch (error) {
    alert('Erro ao enviar comentário. Tente novamente.');
  }
});
</script>
```

---

## 🔒 Segurança

- **CORS** configurado para localhost (ajustar para produção)
- **Comentários** passam por moderação antes de aparecer
- **IP address** capturado para controle de spam
- **Email** dos comentaristas não exposto na API pública
- **Validação** de dados em todos os endpoints

---

## 📦 Dependências Principais

- **Django 5.0** - Framework web
- **Django REST Framework** - API REST
- **django-cors-headers** - CORS
- **django-ckeditor** - Editor de texto rico
- **django-filter** - Filtros avançados
- **Pillow** - Manipulação de imagens
- **python-decouple** - Variáveis de ambiente

---

## 🚀 Deploy (Produção)

### 1. Configurar Variáveis de Ambiente

```env
DEBUG=False
SECRET_KEY=sua-chave-secreta-segura-aqui
ALLOWED_HOSTS=seudominio.com,www.seudominio.com
```

### 2. Coletar Arquivos Estáticos

```powershell
python manage.py collectstatic --no-input
```

### 3. Configurar Banco de Dados

Para PostgreSQL:
```powershell
pip install psycopg2-binary
```

Atualizar `settings.py`:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'grafite_db',
        'USER': 'seu_usuario',
        'PASSWORD': 'sua_senha',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

### 4. Opções de Hospedagem

- **Heroku** - Fácil deploy com Git
- **Railway** - Alternativa moderna ao Heroku
- **PythonAnywhere** - Específico para Python
- **DigitalOcean** - VPS com mais controle
- **AWS/Azure** - Enterprise

---

## 📚 Comandos Úteis

```powershell
# Criar migrações
python manage.py makemigrations

# Aplicar migrações
python manage.py migrate

# Criar superusuário
python manage.py createsuperuser

# Shell interativo
python manage.py shell

# Coletar arquivos estáticos
python manage.py collectstatic

# Verificar projeto
python manage.py check

# Limpar sessões expiradas
python manage.py clearsessions
```

---

## 🐛 Troubleshooting

### Erro: "No module named 'blog'"
```powershell
# Verificar se está no diretório correto
cd backend
python manage.py runserver
```

### Erro: "Table doesn't exist"
```powershell
python manage.py migrate
```

### Erro: "CORS header 'Access-Control-Allow-Origin'"
- Adicionar domínio do frontend em `CORS_ALLOWED_ORIGINS` no `settings.py`

### Erro de Upload de Imagens
```powershell
# Verificar se diretórios existem
mkdir media\autores, media\noticias
```

---

## 📞 Suporte

Para dúvidas ou problemas:
1. Verificar logs do servidor
2. Verificar console do navegador (F12)
3. Verificar painel admin do Django
4. Consultar documentação do Django REST Framework

---

**Status**: ✅ Backend completo e funcional
**Versão**: 1.0.0
**Última atualização**: 18 de Novembro de 2025
