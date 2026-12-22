# Visão Computacional Aplicada com YOLO26 (Curso de 19 Semanas)

Material oficial da disciplina de **Visão Computacional**, estruturado do zero para iniciantes com foco realista nas demandas de mercado em **2026**.

## Estrutura do Semestre (19 Semanas)

* **14 semanas práticas** (`notebooks/01_*.ipynb` a `14_*.ipynb` — pelo menos 1 notebook por aula)
* **1 semana de Prova Teórica** (Semana 9)
* **2 semanas de Entrega de Projetos** (Semana 16: MVP/Auditoria · Semana 17: Demo Day Final)
* **2 semanas de Recuperação** (Semana 18: Teórica/Plantão · Semana 19: Prática/Reentrega)

Veja o mapa completo em [guias/00-cronograma-19-semanas.md](guias/00-cronograma-19-semanas.md).

## Pré-requisitos e Setup Rápido (1 Ambiente Único com `uv`)

Antes de começar, siga estes passos para preparar sua máquina e criar sua cópia do repositório:

1. **Windows (WSL 2 + Ubuntu), Git e conta no GitHub:** se ainda não tem o ambiente preparado (ou precisa verificar espaço entre `C:` e `D:`), siga o guia completo em [guias/00-prerequisitos-windows-wsl2-git.md](guias/00-prerequisitos-windows-wsl2-git.md).
2. **Crie seu repositório pelo Template:** no GitHub, clique em **Use this template → Create a new repository**, clone o **seu** repositório dentro do diretório Linux (`~/projetos/...`) e entre na pasta criada.
3. **Instale o `uv` e sincronize o ambiente único** (todo o curso compartilha **um único ambiente virtual** na raiz do repositório):

```bash
# 1. Instalar o uv (Linux/macOS/WSL2)
curl -LsSf https://astral.sh/uv/install.sh | sh

# 2. Entrar na pasta do seu repositório clonado e sincronizar dependências
cd <nome-do-seu-repositorio>
uv sync

# 3. Registrar o kernel no Jupyter/VS Code (uma única vez)
uv run python -m ipykernel install --user --name visao-2026 --display-name "Visão 2026 (uv)"
```

> Não tem GPU NVIDIA e quer treinar rápido nas Semanas 10–12? Os notebooks de treinamento possuem célula pronta de compatibilidade com **Google Colab (GPU T4)**. Veja detalhes e opção CPU-only em [guias/01-setup-uv-git-colab.md](guias/01-setup-uv-git-colab.md).

## Organização do Repositório

```text
curso-visao-2026/
├── README.md
├── pyproject.toml                 # Dependências únicas do curso (gerenciadas via uv)
├── .gitignore                     # Bloqueia pesos (.pt/.onnx), vídeos e datasets no Git
├── assets/                        # Mídias leves versionadas de exemplo (ex.: zidane.jpg)
├── guias/                         # Guias de apoio (Setup, WSL2, Prova P1, Projeto Final)
├── notebooks/                     # 14 notebooks práticos (Semanas 1–8 e 10–15)
├── src/visao_curso/               # Módulo Python reutilizável para produção (Semanas 14–15)
├── tests/                         # Testes automatizados com pytest (Semana 14)
└── app/                           # Aplicação web interativa em Streamlit (Semana 15)
```
