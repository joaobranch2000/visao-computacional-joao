# Guia 04 — Roteiro do Projeto Final, Entregas (Semanas 16–17) e Recuperação (Semanas 18–19)

O projeto final deve resolver um **problema prático realista** usando Visão Computacional — saindo do simples *"desenhar caixinhas"* para entregar regra de negócio, avaliação séria e interface utilizável.

---

## Requisitos Obrigatórios do Projeto

1. **Dados e Curadoria (Semana 10):**
   - Dataset próprio (coletado e anotado pela equipe) **ou** dataset público auditado/complementado.
   - Separação correta entre `train`, `valid` e `test` **sem *data leakage*** (ex.: frames consecutivos de um mesmo vídeo não podem aparecer em `train` e `test`).
2. **Treinamento e Avaliação (Semanas 11–12):**
   - Treinamento registrado (`best.pt`), análise de `results.csv`/curvas, matriz de confusão e **avaliação oficial no conjunto `test` (`model.val(split='test')`)**.
   - Análise crítica com pelo menos 2 exemplos reais de erro (Falso Positivo / Falso Negativo).
3. **Inteligência Aplicada / Regra de Negócio (Semanas 6–8 ou 13):**
   - Pelo menos **um** mecanismo além da detecção pura: Tracking + contagem/velocidade, zona ROI/alerta, segmentação com área, postura com Pose ou pipeline YOLO + OCR.
4. **Otimização e Produto (Semanas 14–15):**
   - Exportação para **ONNX** com tabela comparativa de latência/FPS (`.pt` vs `.onnx`).
   - Aplicação interativa em **Streamlit** rodando a partir do módulo `src/`.
   - Repositório GitHub limpo (sem pesos gigantes nem datasets no Git, com `README.md` reproduzível).

---

## Cronograma das Entregas (Semanas 16 e 17)

### Semana 16 — Etapa 1: MVP & Auditoria Técnica
* **O que apresentar (5–8 min por equipe):**
  1. Problema e dataset auditado (distribuição de classes, estratégia anti-leakage).
  2. Primeiros resultados de treino (`results.svg`/`results.png`) e validação preliminar em `test`.
  3. Protótipo da regra de negócio funcionando em notebook/vídeo.
* **Objetivo:** Receber feedback orientador antes da banca final para corrigir falhas de dados ou escopo.

### Semana 17 — Etapa 2: Demo Day Final
* **O que entregar:**
  1. Repositório GitHub com `README.md` completo (problema, métricas em `test`, benchmark `.pt` vs `.onnx`, instruções `uv sync`).
  2. Demonstração ao vivo da aplicação Streamlit processando imagem/vídeo inédito.
  3. Defesa técnica respondendo perguntas sobre métricas, erros do modelo e decisões de arquitetura.

---

## Rubrica de Avaliação do Projeto (Total: 10,0 pontos)

| Critério | Peso | O que é avaliado |
| :--- | :---: | :--- |
| **Dados e Metodologia (`train/valid/test`)** | **2,5** | Ausência de *data leakage*, auditoria de classes, uso correto de `split='test'` |
| **Regra de Negócio / Pipeline CV** | **2,5** | Uso real de geometria (`xyxy`), tracking, máscara, pose ou OCR |
| **Análise Crítica e Otimização (ONNX)** | **2,5** | Leitura correta de `mAP`/Precision/Recall, análise de erros e benchmark `.pt` vs `.onnx` |
| **Produto (Streamlit) e Repositório Git** | **2,5** | App funcional, código limpo em `src/`, testes `pytest`, `.gitignore` e `README.md` |

---

## Semanas 18 e 19 — Recuperação

* **Semana 18 (Recuperação 1 — Teórica & Plantão):**
  - Avaliação substitutiva teórica para alunos com nota insuficiente na P1 (Semana 9).
  - Plantão de orientação técnica para equipes com pendências no projeto final.
* **Semana 19 (Recuperação 2 — Prática & Reentrega):**
  - Avaliação prática em laboratório e banca final de reentrega dos projetos ajustados.
