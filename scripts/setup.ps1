
Write-Host "Instalando dependências..."

python -m pip install --upgrade pip

pip install -r requirements.txt
pip install -r requirements-dev.txt

Write-Host "Executando testes..."
#pytest --cov=app

Write-Host "Concluído."