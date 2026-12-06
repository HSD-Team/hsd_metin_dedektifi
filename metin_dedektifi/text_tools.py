"""Metni kelimelere ve cümlelere ayıran yardımcılar. Hazır; değiştirmenize gerek yok.

Analizlerde bu fonksiyonları kullanın:
- words(text): kelimeler, küçük harfle ve metindeki sırasıyla
- sentences(text): cümleler, metindeki hâlleriyle
- turkish_lower(text): Türkçeye uygun küçük harf
"""

import re

# Analizlerde sayılmayan, çok sık geçen kısa kelimeler.
STOPWORDS = frozenset(
    {
        "ama", "ben", "bile", "bir", "biz", "bu", "da", "daha", "de", "diye", "en",
        "gibi", "hem", "her", "için", "ile", "ise", "kadar", "ki", "mi", "mı", "mu",
        "mü", "ne", "o", "olan", "olarak", "ona", "onu", "sen", "siz", "şu", "ve", "ya",
    }
)  # fmt: skip

# Harflerden oluşan kelime; kesme işaretinden sonraki ek de yakalanır ("Ankara'da").
_WORD = re.compile(r"[^\W\d_]+(?:['’][^\W\d_]+)?")
# Cümle sonu: . ! ? … işaretinden (ve varsa kapanan tırnaktan) sonraki boşluk.
_SENTENCE_END = re.compile(r"(?<=[.!?…])\s+|(?<=[.!?…][\"”»])\s+")


def turkish_lower(text: str) -> str:
    """Türkçeye uygun küçük harf: "I" → "ı", "İ" → "i".

    Python'un lower() fonksiyonu "I" harfini "i" yapar; Türkçede "ı" olmalı.
    """
    return text.replace("I", "ı").replace("İ", "i").lower()


def words(text: str) -> list[str]:
    """Metindeki kelimeleri küçük harfle ve metindeki sırasıyla döndürür.

    Kesme işaretinden sonraki ek atılır: "Ankara'da" → "ankara".
    Sayılar ve noktalama işaretleri kelime sayılmaz.
    """
    result = []
    for match in _WORD.findall(turkish_lower(text)):
        result.append(match.replace("’", "'").split("'")[0])
    return result


def sentences(text: str) -> list[str]:
    """Metni cümlelere ayırır. Nokta, ünlem, soru işareti ve "…" cümleyi bitirir.

    Boş bir satır (paragraf arası) da cümleyi bitirir; böylece başlık ayrı bir
    cümle sayılır. Satır içindeki fazla boşluklar teke indirilir.
    """
    result = []
    for paragraph in re.split(r"\n\s*\n", text):
        flat = " ".join(paragraph.split())
        for part in _SENTENCE_END.split(flat):
            if part.strip():
                result.append(part.strip())
    return result
