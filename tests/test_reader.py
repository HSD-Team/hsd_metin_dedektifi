"""Hazır dosya okuma fonksiyonunun testleri. Baştan beri açıktır ve geçer.

tmp_path, pytest'in her test için açtığı geçici bir klasördür.
"""

import pytest

from metin_dedektifi.reader import TextFileError, read_text


def test_read_text_keeps_turkish_letters(tmp_path):
    path = tmp_path / "hikaye.txt"
    path.write_text("Şeyma ığdırlı.", encoding="utf-8")

    assert read_text(path) == "Şeyma ığdırlı."


def test_missing_file_raises_text_file_error(tmp_path):
    with pytest.raises(TextFileError, match="bulunamadı"):
        read_text(tmp_path / "yok.txt")


def test_empty_file_raises_text_file_error(tmp_path):
    path = tmp_path / "bos.txt"
    path.write_text("   \n", encoding="utf-8")

    with pytest.raises(TextFileError, match="boş"):
        read_text(path)


def test_non_utf8_file_raises_text_file_error(tmp_path):
    path = tmp_path / "eski.txt"
    path.write_bytes("Şeker".encode("cp1254"))

    with pytest.raises(TextFileError, match="UTF-8"):
        read_text(path)
