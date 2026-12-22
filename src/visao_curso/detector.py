"""Módulo reutilizável de detecção com YOLO para produção e testes (Semanas 14–15)."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import cv2
import numpy as np
import onnxruntime as ort
import torch
from ultralytics import YOLO


def selecionar_dispositivo(caminho_modelo: str | Path | None = None) -> str | int:
    """Retorna 0 se houver GPU CUDA compatível com o runtime atual; caso contrário 'cpu'."""
    if caminho_modelo is not None and Path(caminho_modelo).suffix.lower() == ".onnx":
        if "CUDAExecutionProvider" not in ort.get_available_providers():
            return "cpu"

    if not torch.cuda.is_available():
        return "cpu"
    try:
        _ = (torch.zeros(1, device="cuda") + 1).item()
        return 0
    except Exception:
        return "cpu"


@dataclass(frozen=True)
class Deteccao:
    """Representa uma única detecção estruturada em coordenadas de pixel (xyxy)."""

    x1: int
    y1: int
    x2: int
    y2: int
    confianca: float
    classe_id: int
    classe_nome: str

    @property
    def centro(self) -> tuple[int, int]:
        """Retorna o ponto central (cx, cy) da bounding box."""
        return ((self.x1 + self.x2) // 2, (self.y1 + self.y2) // 2)

    @property
    def area(self) -> int:
        """Retorna a área da caixa em pixels quadrados."""
        return max(0, self.x2 - self.x1) * max(0, self.y2 - self.y1)


class DetectorYOLO:
    """Wrapper enxuto para inferência com modelos .pt ou .onnx via Ultralytics."""

    def __init__(
        self,
        caminho_modelo: str | Path,
        task: str = "detect",
        device: str | int | None = None,
    ) -> None:
        self.caminho_modelo = Path(caminho_modelo)
        self.device: str | int | None = (
            selecionar_dispositivo(self.caminho_modelo) if device is None else device
        )
        self.model = YOLO(str(self.caminho_modelo), task=task)

    def detectar(
        self,
        imagem_bgr: np.ndarray,
        conf: float = 0.35,
        classes_alvo: Iterable[str] | None = None,
    ) -> list[Deteccao]:
        """Executa detecção em uma imagem BGR e retorna lista tipada de Deteccao."""
        if imagem_bgr is None or imagem_bgr.size == 0:
            raise ValueError("A imagem de entrada está vazia ou inválida.")
        if not 0.0 <= conf <= 1.0:
            raise ValueError("O limiar de confiança 'conf' deve estar entre 0.0 e 1.0.")

        filtro = {c.lower() for c in classes_alvo} if classes_alvo is not None else None
        predict_kwargs: dict[str, object] = {"conf": conf, "verbose": False}
        device = getattr(self, "device", None)
        if device is not None:
            predict_kwargs["device"] = device
        resultados = self.model.predict(imagem_bgr, **predict_kwargs)
        if not resultados:
            return []

        res = resultados[0]
        nomes = res.names or {}
        deteccoes: list[Deteccao] = []

        if res.boxes is None:
            return deteccoes

        for box in res.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
            score = float(box.conf[0])
            cls_id = int(box.cls[0])
            nome = str(nomes.get(cls_id, cls_id))
            if filtro is not None and nome.lower() not in filtro:
                continue
            deteccoes.append(
                Deteccao(
                    x1=x1,
                    y1=y1,
                    x2=x2,
                    y2=y2,
                    confianca=score,
                    classe_id=cls_id,
                    classe_nome=nome,
                )
            )
        return deteccoes


def desenhar_deteccoes(
    imagem_bgr: np.ndarray,
    deteccoes: list[Deteccao],
    cor: tuple[int, int, int] = (0, 220, 100),
) -> np.ndarray:
    """Desenha bounding boxes e rótulos em uma cópia da imagem BGR."""
    canvas = imagem_bgr.copy()
    for det in deteccoes:
        cv2.rectangle(canvas, (det.x1, det.y1), (det.x2, det.y2), cor, 2)
        rotulo = f"{det.classe_nome} {det.confianca:.0%}"
        cv2.putText(
            canvas,
            rotulo,
            (det.x1, max(20, det.y1 - 8)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.55,
            cor,
            2,
            cv2.LINE_AA,
        )
    return canvas
