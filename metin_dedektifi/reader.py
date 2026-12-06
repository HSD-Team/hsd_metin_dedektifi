"""Metin dosyasını okuyan fonksiyon. Hazır; değiştirmenize gerek yok.

Hata yakalama örneği olarak inceleyin: Python'un kendi hatalarını yakalayıp
kullanıcıya anlaşılır mesajı olan kendi hata sınıfımızı fırlatıyoruz.
"""

from pathlib import Path


class TextFileError(Exception):
    """Metin dosyası okunamadığında fırlatılır. Mesajı kullanıcıya gösterilebilir."""


def read_text(path: str | Path) -> str:
    """Dosyayı UTF-8 olarak okuyup içeriğini döndürür.

    Dosya yoksa, UTF-8 değilse ya da boşsa TextFileError fırlatır.
    """
    try:
        with open(path, encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        raise TextFileError(f"Dosya bulunamadı: {path}") from None
    except UnicodeDecodeError:
        raise TextFileError(
            f"Dosya UTF-8 değil: {path}. Not Defteri'nde Farklı Kaydet → UTF-8 seçin."
        ) from None

    if not text.strip():
        raise TextFileError(f"Dosya boş: {path}")
    return text
