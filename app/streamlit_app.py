"""Aplicação Web de Visão Computacional com Streamlit e YOLO26 (Semana 15)."""

from __future__ import annotations

import tempfile
from collections import Counter
from pathlib import Path

import cv2
import numpy as np
import streamlit as st

from visao_curso.detector import DetectorYOLO, desenhar_deteccoes

st.set_page_config(page_title="Visão Computacional 2026 — Detector", layout="wide")
st.title("Detector Inteligente com YOLO26")
st.caption("Projeto de Visão Computacional (Semanas 14–15: ONNX/PT + Módulo Python + Streamlit)")


def resolver_modelo_padrao() -> str:
    candidatos = (
        Path("yolo26n.pt"),
        Path("notebooks/yolo26n.pt"),
        Path("saidas/modelos/yolo26n.pt"),
    )
    for caminho in candidatos:
        if caminho.exists():
            return str(caminho)
    return "yolo26n.pt"


@st.cache_resource
def carregar_detector(caminho_modelo: str) -> DetectorYOLO:
    return DetectorYOLO(caminho_modelo)


with st.sidebar:
    st.header("Configurações do Modelo")
    caminho_modelo = st.text_input("Modelo (.pt ou .onnx)", value=resolver_modelo_padrao())
    conf = st.slider("Confiança mínima", min_value=0.10, max_value=0.95, value=0.40, step=0.05)
    classes_texto = st.text_input("Filtrar classes (opcional, separadas por vírgula)", value="")
    limite_alerta = st.number_input("Alerta se total de objetos >=", min_value=1, value=3)

classes_alvo = [c.strip() for c in classes_texto.split(",") if c.strip()] or None

try:
    detector = carregar_detector(caminho_modelo)
except Exception as exc:
    st.error(f"Não foi possível carregar o modelo '{caminho_modelo}': {exc}")
    st.stop()

aba_img, aba_vid = st.tabs(["Imagem", "Vídeo (.mp4)"])

with aba_img:
    arquivo_img = st.file_uploader("Envie uma imagem", type=["jpg", "jpeg", "png", "webp"])
    if arquivo_img is not None:
        bytes_img = np.frombuffer(arquivo_img.read(), dtype=np.uint8)
        img_bgr = cv2.imdecode(bytes_img, cv2.IMREAD_COLOR)
        if img_bgr is None:
            st.error("Não foi possível decodificar a imagem enviada.")
            st.stop()

        deteccoes = detector.detectar(img_bgr, conf=conf, classes_alvo=classes_alvo)
        img_anotada = desenhar_deteccoes(img_bgr, deteccoes)

        col1, col2 = st.columns(2)
        col1.image(
            cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB),
            caption="Entrada",
            width="stretch",
        )
        col2.image(
            cv2.cvtColor(img_anotada, cv2.COLOR_BGR2RGB),
            caption=f"Detecções ({len(deteccoes)})",
            width="stretch",
        )

        contagem = Counter(d.classe_nome for d in deteccoes)
        if len(deteccoes) >= limite_alerta:
            st.warning(f"Alerta de regra de negócio: {len(deteccoes)} objetos detectados!")
        st.json({"total": len(deteccoes), "por_classe": dict(contagem)})

with aba_vid:
    arquivo_vid = st.file_uploader("Envie um vídeo curto (.mp4)", type=["mp4", "mov", "avi"])
    if arquivo_vid is not None and st.button("Processar vídeo"):
        with tempfile.NamedTemporaryFile(suffix=".mp4", delete=False) as tmp_in:
            tmp_in.write(arquivo_vid.read())
            caminho_in = Path(tmp_in.name)

        caminho_out = caminho_in.with_name(f"{caminho_in.stem}_anotado.mp4")
        cap = cv2.VideoCapture(str(caminho_in))
        if not cap.isOpened():
            st.error("Não foi possível abrir o arquivo de vídeo enviado.")
            st.stop()
        fps = cap.get(cv2.CAP_PROP_FPS) or 25.0
        largura = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        altura = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) or 1

        writer = cv2.VideoWriter(
            str(caminho_out),
            cv2.VideoWriter_fourcc(*"mp4v"),
            fps,
            (largura, altura),
        )
        progresso = st.progress(0)
        frame_idx = 0
        max_objetos = 0

        while True:
            ok, frame = cap.read()
            if not ok:
                break
            deteccoes = detector.detectar(frame, conf=conf, classes_alvo=classes_alvo)
            max_objetos = max(max_objetos, len(deteccoes))
            writer.write(desenhar_deteccoes(frame, deteccoes))
            frame_idx += 1
            progresso.progress(min(1.0, frame_idx / total_frames))

        cap.release()
        writer.release()

        st.success(
            f"Vídeo processado ({frame_idx} frames). Pico simultâneo: {max_objetos} objetos."
        )
        st.video(str(caminho_out))
