# Guia 03 — Roteiro da Prova Teórica (Semana 9)

A Prova Teórica (P1) avalia se você entende os **fundamentos matemáticos e arquiteturais** por trás do código construído nas Semanas 1 a 8.

---

## Tópicos Cobrados

1. **Imagem Digital e Visão Clássica (Semanas 1–3):**
   - Estrutura matricial (`altura × largura × canais`) e tipos de dados (`uint8`, escala `0–255`).
   - Diferença entre **BGR** (OpenCV), **RGB** (Pillow/Matplotlib) e **HSV** (segmentação por matiz/cor).
   - Papel de suavização (`GaussianBlur`), bordas (`Canny`), operações morfológicas e ROI.
   - Conceito de FPS e processamento frame a frame com `VideoCapture` / `VideoWriter`.

2. **Deep Learning Visual (Semana 4):**
   - Limitações da programação baseada em regras manuais para imagens naturais.
   - Intuição de **CNNs** (convolução, mapas de características e camadas de decisão).
   - Diferença entre **Classificação**, **Detecção**, **Segmentação** e **Estimativa de Pose**.
   - O que significa *Transfer Learning* (*Fine-tuning*) e *Overfitting* vs. *Underfitting*.

3. **Detecção, Geometria e Métricas (Semanas 5–8):**
   - Formatos de Bounding Box: **`xyxy`** (cantos em pixels) vs. **`xywh` normalizado** (formato de rótulo YOLO `[0, 1]`).
   - Cálculo e significado de **IoU (Intersection over Union)**:
     $$\text{IoU} = \frac{\text{Área de Interseção}}{\text{Área de União}}$$
   - O que é **NMS (Non-Maximum Suppression)** e o avanço da inferência **end-to-end (NMS-free)** no **YOLO26**.
   - **Matriz de Confusão** em detecção (`TP`, `FP`, `FN` e o papel de `Background`).
   - Trade-off entre **Precision** (poucos alarmes falsos) e **Recall** (poucas omissões).
   - Significado de **mAP50** (`IoU >= 0.50`) vs. **mAP50-95**.
   - Por que `model.predict()` sozinho gera contagem inflada em vídeo e como **Object Tracking** (`track_id`) resolve.

---

## Questões de Revisão (Autoavaliação)

1. Por que uma caixa prevista enorme que engloba o objeto inteiro + o fundo ainda recebe nota ruim no `mAP50`?
2. Se um sistema de segurança industrial exige **nunca deixar um trabalhador sem capacete passar despercebido**, mesmo aceitando alguns alarmes falsos para revisão humana, você deve priorizar **Precision** ou **Recall**? Como ajustar o parâmetro `conf`?
3. Converta mentalmente um rótulo YOLO `0 0.50 0.50 0.20 0.40` em uma imagem de `1000 × 500` pixels para coordenadas `xyxy`.
4. Qual a diferença prática entre rodar `model.predict()` em cada frame de um vídeo e rodar `model.track(persist=True)`?
5. Em que cenário real você escolheria `-obb` ou `-seg` em vez de detecção padrão com retângulo alinhado aos eixos?
