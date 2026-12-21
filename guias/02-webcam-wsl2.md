# Guia 02 — Configurando Webcam no WSL 2 (Opcional)

Todos os notebooks do curso funcionam **sem webcam** usando vídeos `.mp4` ou imagens locais. Caso queira usar uma webcam USB dentro do **WSL 2 (Ubuntu)**, siga os passos abaixo.

## Passo 1 — Instalar `usbipd-win` no Windows

1. Abra o **PowerShell como Administrador**.
2. Instale:
   ```powershell
   winget install usbipd
   ```
3. Feche e abra um novo PowerShell como Administrador.

## Passo 2 — Identificar e Anexar a Câmera

No PowerShell (Administrador), com a webcam conectada:

```powershell
usbipd list
```

Localize sua webcam e anote o **BUSID** (ex.: `1-4`). Em seguida, execute:

```powershell
usbipd bind --busid 1-4
usbipd attach --wsl --busid 1-4
```

## Passo 3 — Verificar no Ubuntu (WSL 2)

No terminal do WSL 2:

```bash
ls -l /dev/video*
```

Se `/dev/video0` aparecer, garanta que seu usuário pertence ao grupo `video`:

```bash
sudo usermod -aG video $USER
```

> **Dicas práticas:**
> * Sempre que reiniciar o Windows ou desconectar o cabo USB, rode novamente `usbipd attach --wsl --busid <BUSID>`.
> * No OpenCV dentro do WSL 2, muitas webcams funcionam melhor forçando codec MJPG e 640×480 (`cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))`).
> * Se estiver em ambiente sem servidor gráfico (headless), grave a saída com `cv2.VideoWriter` em vez de chamar `cv2.imshow()`.
