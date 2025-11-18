# 🚀 GUIA DE INÍCIO RÁPIDO

## Instalação em 5 Passos

### 1️⃣ Executar Script de Configuração

```powershell
cd backend
.\setup.ps1
```

Este script irá:
- Criar ambiente virtual
- Instalar dependências
- Criar arquivo .env
- Criar diretórios necessários
- Executar migrações
- Criar superusuário

### 2️⃣ Popular Banco de Dados (Opcional)

```powershell
python populate_db.py
```

Isso criará:
- 3 autores
- 5 categorias
- 4 notícias publicadas (+ 1 rascunho)
- 8 comentários (6 aprovados + 2 pendentes)

### 3️⃣ Iniciar Servidor

```powershell
python manage.py runserver
```

### 4️⃣ Acessar Admin

Abra: http://localhost:8000/admin/

Login com credenciais criadas no passo 1

### 5️⃣ Testar API

Abra: http://localhost:8000/api/noticias/

---

## 📋 Comandos Essenciais

```powershell
# Ativar ambiente virtual
.\venv\Scripts\Activate.ps1

# Criar migrações
python manage.py makemigrations

# Aplicar migrações
python manage.py migrate

# Iniciar servidor
python manage.py runserver

# Popular dados de exemplo
python populate_db.py

# Acessar shell Django
python manage.py shell
```

---

## 🎯 Endpoints Principais

### Listar Notícias Publicadas
```
GET http://localhost:8000/api/noticias/
```

### Detalhes de uma Notícia
```
GET http://localhost:8000/api/noticias/nova-oficina-grafite/
```

### Notícias em Destaque
```
GET http://localhost:8000/api/noticias/destaques/
```

### Adicionar Comentário
```
POST http://localhost:8000/api/noticias/nova-oficina-grafite/comentar/
Content-Type: application/json

{
  "nome": "João Silva",
  "email": "joao@example.com",
  "comentario": "Ótima notícia!"
}
```

### Listar Categorias
```
GET http://localhost:8000/api/categorias/
```

### Filtrar por Categoria
```
GET http://localhost:8000/api/noticias/?categorias__slug=oficinas
```

---

## 🔐 Gerenciar Conteúdo

### Criar Nova Notícia

1. Acesse: http://localhost:8000/admin/blog/noticia/
2. Clique em "Adicionar Notícia"
3. Preencha os campos
4. Marque "Publicado" para tornar visível
5. Salvar

### Aprovar Comentários

1. Acesse: http://localhost:8000/admin/blog/comentario/
2. Selecione comentários pendentes
3. Ações → "Aprovar comentários selecionados"

---

## ⚠️ Troubleshooting

### Erro de importação
```powershell
pip install -r requirements.txt
```

### Banco de dados não existe
```powershell
python manage.py migrate
```

### Permissão negada no PowerShell
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## 📱 Próximos Passos

1. ✅ Backend funcionando
2. 📝 Criar notícias no admin
3. 🎨 Integrar com frontend
4. 🚀 Deploy em produção

---

**Dúvidas?** Consulte o README.md completo!
