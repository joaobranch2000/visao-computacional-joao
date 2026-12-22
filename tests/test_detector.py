"""Testes unitários de contrato para o módulo visao_curso.detector (Semana 14)."""

from __future__ import annotations

from types import SimpleNamespace

import numpy as np
import pytest

from visao_curso.detector import (
    Deteccao,
    DetectorYOLO,
    desenhar_deteccoes,
    selecionar_dispositivo,
)


class _FakeTensor:
    def __init__(self, values: list[float]) -> None:
        self._values = values

    def tolist(self) -> list[float]:
        return list(self._values)

    def __getitem__(self, idx: int):
        return _FakeTensor(self._values) if idx == 0 else self._values[idx]

    def __float__(self) -> float:
        return float(self._values[0])

    def __int__(self) -> int:
        return int(self._values[0])


class _FakeModel:
    def predict(self, img: np.ndarray, conf: float = 0.35, verbose: bool = False):
        box1 = SimpleNamespace(
            xyxy=[_FakeTensor([10.0, 20.0, 110.0, 220.0])],
            conf=[_FakeTensor([0.92])],
            cls=[_FakeTensor([0])],
        )
        box2 = SimpleNamespace(
            xyxy=[_FakeTensor([150.0, 50.0, 250.0, 150.0])],
            conf=[_FakeTensor([0.81])],
            cls=[_FakeTensor([2])],
        )
        return [SimpleNamespace(boxes=[box1, box2], names={0: "person", 2: "car"})]


def _detector_com_mock() -> DetectorYOLO:
    det = DetectorYOLO.__new__(DetectorYOLO)
    det.model = _FakeModel()
    return det


def test_detectar_retorna_deteccoes_estruturadas() -> None:
    img = np.zeros((300, 400, 3), dtype=np.uint8)
    det = _detector_com_mock()

    saida = det.detectar(img, conf=0.5)

    assert len(saida) == 2
    assert isinstance(saida[0], Deteccao)
    assert saida[0].classe_nome == "person"
    assert saida[0].centro == (60, 120)
    assert saida[0].area == 20_000


def test_detectar_filtra_classes_alvo() -> None:
    img = np.zeros((300, 400, 3), dtype=np.uint8)
    det = _detector_com_mock()

    saida = det.detectar(img, classes_alvo=["car"])

    assert len(saida) == 1
    assert saida[0].classe_nome == "car"


def test_detectar_valida_entrada_invalida() -> None:
    det = _detector_com_mock()

    with pytest.raises(ValueError):
        det.detectar(np.array([], dtype=np.uint8))

    with pytest.raises(ValueError):
        det.detectar(np.zeros((64, 64, 3), dtype=np.uint8), conf=1.5)


def test_desenhar_deteccoes_nao_altera_imagem_original() -> None:
    img = np.zeros((200, 200, 3), dtype=np.uint8)
    deteccao = Deteccao(10, 10, 80, 80, 0.95, 0, "person")

    anotada = desenhar_deteccoes(img, [deteccao])

    assert anotada.shape == img.shape
    assert np.all(img == 0)
    assert np.any(anotada > 0)


def test_selecionar_dispositivo_faz_fallback_para_cpu(monkeypatch: pytest.MonkeyPatch) -> None:
    import torch

    monkeypatch.setattr(torch.cuda, "is_available", lambda: True)
    monkeypatch.setattr(
        torch,
        "zeros",
        lambda *args, **kwargs: (_ for _ in ()).throw(RuntimeError("no kernel image")),
    )

    assert selecionar_dispositivo("yolo26n.pt") == "cpu"


def test_detectar_repassa_device_configurado() -> None:
    chamadas: list[dict[str, object]] = []

    class _RecordingModel(_FakeModel):
        def predict(self, img: np.ndarray, **kwargs):
            chamadas.append(kwargs)
            return super().predict(img, conf=float(kwargs["conf"]), verbose=bool(kwargs["verbose"]))

    det = DetectorYOLO.__new__(DetectorYOLO)
    det.model = _RecordingModel()
    det.device = "cpu"

    det.detectar(np.zeros((100, 100, 3), dtype=np.uint8), conf=0.4)

    assert chamadas == [{"conf": 0.4, "verbose": False, "device": "cpu"}]
