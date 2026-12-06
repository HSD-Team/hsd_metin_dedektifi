"""Rapor testleri. İlk test baştan beri açıktır; D6 testi skip ile kapalıdır."""

import json
from pathlib import Path

import pytest

from metin_dedektifi.reader import read_text
from metin_dedektifi.report import build_report, save_report

SAMPLE_FILE = Path(__file__).parent.parent / "data" / "ornek.txt"


def test_build_report_has_every_section():
    report = build_report(read_text(SAMPLE_FILE), source="data/ornek.txt")

    assert set(report) == {
        "kaynak",
        "kelime_sayisi",
        "en_sik_kelimeler",
        "anagram_gruplari",
        "en_uzun_cumle",
        "okuma_suresi",
        "kelime_zenginligi",
    }
    assert report["kelime_sayisi"] > 200


@pytest.mark.skip(reason="D6 görevi")
def test_save_report_keeps_turkish_letters(tmp_path):
    report = {"kaynak": "deneme", "en_uzun_cumle": "Şeyma ığdırlı."}
    path = tmp_path / "rapor.json"

    assert save_report(report, path) == path
    raw = path.read_text(encoding="utf-8")
    assert "Şeyma ığdırlı." in raw  # "Ş" gibi kodlar değil, harflerin kendisi
    assert json.loads(raw) == report
