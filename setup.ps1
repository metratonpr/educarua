# Script de Inicialização do Backend Django
# Grafite que Transforma

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  BACKEND DJANGO - GRAFITE QUE TRANSFORMA" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Verificar se está no diretório correto
if (-not (Test-Path "manage.py")) {
    Write-Host "[ERRO] Arquivo manage.py não encontrado!" -ForegroundColor Red
    Write-Host "Execute este script dentro da pasta 'backend'" -ForegroundColor Yellow
    exit 1
}

Write-Host "[1/7] Criando ambiente virtual..." -ForegroundColor Green
if (-not (Test-Path "venv")) {
    python -m venv venv
    Write-Host "  ✓ Ambiente virtual criado" -ForegroundColor Green
} else {
    Write-Host "  ✓ Ambiente virtual já existe" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "[2/7] Ativando ambiente virtual..." -ForegroundColor Green
& .\venv\Scripts\Activate.ps1

Write-Host ""
Write-Host "[3/7] Instalando dependências..." -ForegroundColor Green
pip install -r requirements.txt --quiet

Write-Host ""
Write-Host "[4/7] Criando arquivo .env..." -ForegroundColor Green
if (-not (Test-Path ".env")) {
    Copy-Item .env.example .env
    Write-Host "  ✓ Arquivo .env criado - EDITE com suas configurações!" -ForegroundColor Yellow
} else {
    Write-Host "  ✓ Arquivo .env já existe" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "[5/7] Criando diretórios de mídia..." -ForegroundColor Green
$dirs = @("media", "media\autores", "media\noticias", "media\uploads", "static", "staticfiles")
foreach ($dir in $dirs) {
    if (-not (Test-Path $dir)) {
        New-Item -ItemType Directory -Path $dir -Force | Out-Null
        Write-Host "  ✓ Criado: $dir" -ForegroundColor Green
    }
}

Write-Host ""
Write-Host "[6/7] Executando migrações..." -ForegroundColor Green
python manage.py makemigrations
python manage.py migrate

Write-Host ""
Write-Host "[7/7] Criando superusuário..." -ForegroundColor Green
Write-Host "Preencha os dados para acessar o admin:" -ForegroundColor Yellow
python manage.py createsuperuser

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  ✓ CONFIGURAÇÃO CONCLUÍDA!" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Para iniciar o servidor:" -ForegroundColor White
Write-Host "  python manage.py runserver" -ForegroundColor Yellow
Write-Host ""
Write-Host "Acesse:" -ForegroundColor White
Write-Host "  Admin:  http://localhost:8000/admin/" -ForegroundColor Cyan
Write-Host "  API:    http://localhost:8000/api/" -ForegroundColor Cyan
Write-Host ""
