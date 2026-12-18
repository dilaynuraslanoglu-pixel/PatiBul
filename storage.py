import json
from pathlib import Path

PROJE_KLASORU = Path(__file__).resolve().parent.parent
DATA_KLASORU = PROJE_KLASORU / "data"
DOSYA_YOLU = DATA_KLASORU / "hayvanlar.json"


def hayvanlari_kaydet(hayvanlar):
    DATA_KLASORU.mkdir(parents=True, exist_ok=True)

    veriler = [
        hayvan.sozluge_cevir()
        for hayvan in hayvanlar
    ]

    with open(DOSYA_YOLU, "w", encoding="utf-8") as dosya:
        json.dump(veriler, dosya, ensure_ascii=False, indent=4)


def hayvanlari_yukle():
    if not DOSYA_YOLU.exists():
        return []

    with open(DOSYA_YOLU, "r", encoding="utf-8") as dosya:
        veriler = json.load(dosya)

    from .models import Hayvan

    return [
        Hayvan.sozlukten_olustur(veri)
        for veri in veriler
    ]
