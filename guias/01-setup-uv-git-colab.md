# Guia 01 — Setup Único (`uv`), Git Essencial e Google Colab

Este guia substitui a criação de múltiplos ambientes por aula. Você configurará **um único ambiente** para todas as 19 semanas.

---

## 1. Instalando o `uv`

O `uv` gerencia versões do Python e ambientes virtuais em segundos.

**Linux / macOS / WSL2 (Ubuntu):**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```
Feche e reabra o terminal e confira:
```bash
uv --version
```

**Windows (PowerShell):**
```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

---

## 2. Criando o Ambiente Único do Curso

Entre na pasta `curso-visao-2026/` e sincronize o projeto:

```bash
cd curso-visao-2026
uv sync
```

> **Sem GPU NVIDIA e com internet lenta?**
> Para baixar PyTorch somente-CPU (muito menor) dentro do ambiente criado pelo `uv`, execute após criar a `.venv`:
> ```bash
> uv pip install --torch-backend=cpu torch torchvision
> ```

---

## 3. Registrando o Kernel no Jupyter / VS Code

Registre o ambiente uma única vez para que ele apareça nos notebooks:

```bash
uv run python -m ipykernel install --user --name visao-2026 --display-name "Visão 2026 (uv)"
```

No VS Code:
1. Abra qualquer arquivo em `notebooks/`.
2. Clique em **Select Kernel** (canto superior direito) → **Jupyter Kernel...** → **Visão 2026 (uv)**.
3. Se não aparecer imediatamente, pressione `Ctrl+Shift+P` → `Developer: Reload Window`.

---

## 4. Git Essencial para Visão Computacional

Regras de ouro para nunca estragar seu repositório no GitHub:

1. **Nunca suba arquivos pesados:** pesos `.pt`/`.onnx`, vídeos `.mp4` e pastas `datasets/` ou `runs/` devem ficar no `.gitignore`.
2. **Fluxo diário individual ou em dupla:**
   ```bash
   git status
   git add notebooks/ src/ README.md
   git commit -m "feat: implementa contagem por tracking na semana 7"
   git push origin main
   ```
3. **Autenticação recomendada:** use **GitHub CLI (`gh auth login`)** ou chave SSH no WSL2/Linux em vez de copiar tokens clássicos a cada push.

---

## 5. Modo Híbrido com Google Colab (Semanas 10 a 12)

Se o seu computador não tiver placa de vídeo NVIDIA dedicada, o treinamento customizado da Semana 11 pode rodar gratuitamente em GPU T4 no Google Colab:

1. Acesse [https://colab.research.google.com/](https://colab.research.google.com/).
2. Menu **Ambiente de execução → Alterar tipo de ambiente de execução → T4 GPU**.
3. Envie o notebook (`10_treinamento_customizado_yolo_gpu.ipynb` ou `11_...`).
4. Na primeira célula de setup do notebook, descomente e rode `!pip install -q ultralytics`.
5. Ao final do treino, baixe apenas `best.pt`, `results.csv` e os gráficos para continuar localmente nas Semanas 13–15.
