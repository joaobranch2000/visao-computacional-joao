# Guia 00 — Pré-requisitos: Windows, WSL 2 (`C:` vs `D:`), Ubuntu, Git e GitHub

Antes da Aula 01, garanta que o seu computador tenha **Linux (nativo, WSL 2 ou macOS)**, **Git** instalado e uma **conta no GitHub** configurada.

> **Já usa Linux ou macOS nativo?** Pule os Passos 1 e 2 e vá direto para o **Passo 3 (Git)**, **Passo 4 (GitHub)** e **Passo 5 (Template do curso)**.

Se você usa **Windows**, siga exatamente esta ordem:

1. **Passo 1:** Verificar espaço livre em `C:` vs `D:` e habilitar o **WSL 2**
2. **Passo 2:** Instalar o **Ubuntu** (e movê-lo para `D:` se `C:` tiver pouco espaço)
3. **Passo 3:** Instalar e configurar o **Git** no Ubuntu
4. **Passo 4:** Criar sua **conta no GitHub** e autenticar no terminal
5. **Passo 5:** Criar sua cópia do repositório (**Use this template**) e clonar no Ubuntu

---

## Passo 1 — Verificar Espaço Livre (`C:` vs `D:`) e Habilitar o WSL 2

Muitos computadores Windows possuem dois discos (`C:` para o sistema e `D:` para arquivos). Instalar o Linux sem checar o espaço disponível pode lotar o disco `C:` no meio do semestre.

### 1.1. Checar o espaço livre antes de instalar

Abra o **Explorador de Arquivos → Este Computador** ou execute no **PowerShell**:

```powershell
Get-PSDrive -PSProvider FileSystem | Select-Object Name, @{N='Livre_GB';E={[math]::Round($_.Free/1GB,2)}}
```

* **Regra prática:** reserve pelo menos **25 a 30 GB livres** para o curso (Ubuntu + ambiente `.venv` com PyTorch/Ultralytics + cache do `uv` + datasets e vídeos).
* Se o drive `C:` estiver com pouco espaço livre e o drive `D:` tiver mais espaço, instale o Ubuntu normalmente e **mova-o para `D:`** no Passo 2.

### 1.2. Habilitar a infraestrutura do WSL 2

1. Clique no **Menu Iniciar**, digite **PowerShell**, clique com o botão direito e selecione **Executar como Administrador**.
2. Execute os comandos abaixo:

```powershell
wsl --install --no-distribution
wsl --set-default-version 2
```

3. **Reinicie o computador** quando o Windows solicitar (etapa obrigatória na primeira ativação).

---

## Passo 2 — Instalar o Ubuntu (e Mover para `D:` se Necessário)

### 2.1. Instalar e inicializar o Ubuntu

1. Após reiniciar o Windows, abra novamente o **PowerShell como Administrador** e execute:

```powershell
wsl --install -d Ubuntu
```

2. Na janela do **Ubuntu** que abrir automaticamente:
   * Escolha um **nome de usuário Linux** (em letras minúsculas e sem espaços, ex.: `aluno`).
   * Crie uma **senha** e confirme (no terminal Linux, nenhum caractere ou asterisco aparece enquanto você digita — isso é normal).
3. Atualize os pacotes básicos do Ubuntu:

```bash
sudo apt update && sudo apt upgrade -y
```

### 2.2. Mover o Ubuntu para o drive `D:` (apenas se `C:` tiver pouco espaço)

Se `C:` estiver apertado e você quiser armazenar o Ubuntu no disco `D:`:

1. Feche a janela do Ubuntu e, no **PowerShell (Administrador)**, atualize o WSL e pare a distribuição:

```powershell
wsl --update
wsl --list --verbose
wsl --terminate Ubuntu
```

2. **Método moderno (Windows 11 / WSL 2.3 ou superior):** mova diretamente para `D:\WSL\Ubuntu`:

```powershell
mkdir D:\WSL\Ubuntu
wsl --manage Ubuntu --move "D:\WSL\Ubuntu"
```

3. **Método alternativo (se `--manage --move` não existir na sua versão do Windows):**

```powershell
mkdir D:\WSLBackup
wsl --export Ubuntu D:\WSLBackup\ubuntu.tar
wsl --unregister Ubuntu
mkdir D:\WSL\Ubuntu
wsl --import Ubuntu D:\WSL\Ubuntu D:\WSLBackup\ubuntu.tar --version 2
```

> Se usar o método alternativo (`--import`), o Ubuntu pode abrir inicialmente como `root`. Para restaurar seu usuário padrão:
> 1. Abra o Ubuntu e crie/edite `/etc/wsl.conf` substituindo `seu_usuario` pelo nome criado no passo 2.1:
>    ```bash
>    printf "[user]\ndefault = seu_usuario\n" | sudo tee /etc/wsl.conf
>    ```
> 2. No PowerShell, reinicie o WSL com `wsl --shutdown`.
> 3. Abra o Ubuntu, confirme que entrou no seu usuário normal (`whoami`) e então remova o backup temporário `D:\WSLBackup`.

### 2.3. Confirmação final do WSL 2

No terminal do **Ubuntu**, confira o espaço livre no diretório Linux:

```bash
df -h ~
```

E no **PowerShell**, confirme que a versão é `2`:

```powershell
wsl --list --verbose
```

> **Regra importante de desempenho:** trabalhe **sempre** dentro do sistema de arquivos do Linux (ex.: `~/projetos/...`), nunca dentro de `/mnt/c/...` ou `/mnt/d/...`. Rodar Python, `uv` e datasets dentro de `/mnt/c/` deixa o disco muito mais lento e consome espaço em `C:`.

---

## Passo 3 — Instalar e Configurar o Git

### Dentro do Ubuntu (WSL 2) — ambiente principal do curso

1. Abra o terminal do **Ubuntu** e verifique se o Git já está instalado:

```bash
git --version
```

2. Caso não esteja instalado (ou queira atualizar):

```bash
sudo apt update && sudo apt install -y git
```

3. Configure sua identidade global no Git usando o **mesmo e-mail** da sua conta do GitHub:

```bash
git config --global user.name "Seu Nome"
git config --global user.email "seu_email@exemplo.com"
```

### No Windows nativo (opcional)

Caso precise do Git também fora do WSL 2, baixe o instalador oficial em [https://git-scm.com/downloads/win](https://git-scm.com/downloads/win) ou instale via PowerShell:

```powershell
winget install --id Git.Git -e --source winget
```

---

## Passo 4 — Criar Conta no GitHub e Configurar Autenticação

1. Acesse [https://github.com/](https://github.com/) e clique em **Sign up**.
2. Cadastre um **e-mail pessoal ou acadêmico válido** (prefira um e-mail permanente, pois sua conta servirá como portfólio profissional).
3. Escolha um **nome de usuário profissional** e conclua a verificação por e-mail.
4. **Autenticação recomendada dentro do Ubuntu (WSL 2):** instale o GitHub CLI (`gh`) para não precisar copiar tokens a cada `git push`:

```bash
sudo apt update && sudo apt install -y gh
gh auth login
```

Durante o assistente do `gh auth login`, selecione:
* `GitHub.com`
* `HTTPS` (ou `SSH`, se preferir gerar/enviar chave SSH automaticamente)
* `Login with a web browser` — copie o código exibido, pressione `Enter` e autorize no navegador.

---

## Passo 5 — Criar seu Repositório a partir do Template e Clonar

Para evitar conflitos ao editar notebooks ao longo do semestre, cada aluno trabalha em **seu próprio repositório independente** criado a partir do template oficial do curso:

1. No navegador, acesse a página do repositório oficial do curso no GitHub.
2. Clique no botão verde **Use this template → Create a new repository**.
3. Escolha um nome claro (ex.: `visao-computacional-seu-nome`) e finalize a criação.
4. No terminal do **Ubuntu (WSL 2)**, crie sua pasta de projetos no diretório Linux e clone o **seu** repositório:

```bash
mkdir -p ~/projetos
cd ~/projetos
git clone <URL-DO-SEU-REPOSITORIO>
cd <nome-do-seu-repositorio>
```

5. *(Se usar VS Code no Windows)* Instale a extensão oficial **WSL** no VS Code do Windows e abra o projeto diretamente a partir do terminal do Ubuntu:

```bash
code .
```

6. Agora siga para o [Guia 01 — Setup Único (`uv`), Git Essencial e Google Colab](01-setup-uv-git-colab.md) para instalar o `uv`, rodar `uv sync` e registrar o kernel Jupyter.

---

## Checklist Rápido antes da Aula 01

Execute estes comandos dentro do terminal do **Ubuntu** e confirme que todos respondem sem erro:

```bash
df -h ~            # Espaço livre adequado no disco Linux
git --version      # Git instalado
git config --list  # user.name e user.email configurados
gh auth status     # Conta GitHub autenticada
```
