# 1. Configurar SSH e identidade local do João (não altera seu usuário global 'saulo')
git remote set-url origin git@github-joao:joaobranch2000/visao-computacional-joao.git
git config user.name "joaobranch2000"
git config user.email "joao@gmail.com"
ssh -T git@github-joao

# 2. Baixar e aplicar as atualizações de hoje do seu repositório oficial
git fetch upstream
git checkout upstream/main -- .gitignore README.md app/ guias/ src/ tests/ notebooks/04_*.ipynb notebooks/05_*.ipynb notebooks/06_*.ipynb notebooks/07_*.ipynb notebooks/08_*.ipynb notebooks/10_*.ipynb notebooks/11_*.ipynb notebooks/12_*.ipynb

# 3. Sincronizar o ambiente Python, registrar kernel temporário e rodar testes
uv sync
uv run python -m ipykernel install --user --name visao-teste-joao --display-name "Visão Teste João (uv)"
uv run pytest

# 4. Conferir alterações trazidas e registrar no repositório do João antes dos testes
git status
git add .
git commit -m "chore: sincroniza atualizações do professor"
git push origin main