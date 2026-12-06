"""Analizleri tek bir raporda birleştirir, konsola yazdırır ve rapor.json olarak kaydeder."""

import json  # D6'da kullanacaksınız  # noqa: F401
from pathlib import Path

from metin_dedektifi.analyses import (
    anagram_groups,
    longest_sentence,
    reading_time,
    top_words,
    vocabulary_richness,
)
from metin_dedektifi.text_tools import words


def build_report(text: str, source: str) -> dict:
    """Bütün analizleri çalıştırıp tek bir sözlükte toplar. Hazır."""
    minutes, seconds = reading_time(text)
    return {
        "kaynak": source,
        "kelime_sayisi": len(words(text)),
        "en_sik_kelimeler": [{"kelime": word, "adet": count} for word, count in top_words(text)],
        "anagram_gruplari": anagram_groups(text),
        "en_uzun_cumle": longest_sentence(text),
        "okuma_suresi": {"dakika": minutes, "saniye": seconds},
        "kelime_zenginligi": vocabulary_richness(text),
    }


def print_report(report: dict) -> None:
    """Raporu konsola okunur biçimde yazdırır. Hazır.

    Bir analiz henüz yazılmadıysa onun yerine hangi görevin beklendiği yazılır.
    """
    waiting = "— ({} görevi bekliyor)"

    print(f"=== Metin Dedektifi: {report['kaynak']} ===")
    print(f"Kelime sayısı: {report['kelime_sayisi']}")

    duration = report["okuma_suresi"]
    if duration["dakika"] or duration["saniye"]:
        print(f"Okuma süresi: {duration['dakika']} dk {duration['saniye']} sn")
    else:
        print("Okuma süresi:", waiting.format("D4"))

    print("En sık geçen kelimeler:")
    if report["en_sik_kelimeler"]:
        for rank, item in enumerate(report["en_sik_kelimeler"], start=1):
            print(f"  {rank:>2}. {item['kelime']} ({item['adet']})")
    else:
        print(" ", waiting.format("D1"))

    groups = report["anagram_gruplari"]
    if groups:
        print("Anagram grupları:", " · ".join(", ".join(group) for group in groups))
    else:
        print("Anagram grupları:", waiting.format("D2"))

    longest = report["en_uzun_cumle"]
    print("En uzun cümle:", f'"{longest}"' if longest else waiting.format("D3"))

    richness = report["kelime_zenginligi"]
    print("Kelime zenginliği:", richness if richness else waiting.format("D7 ⭐"))


def save_report(report: dict, path: str | Path) -> Path | None:
    """Raporu JSON dosyasına yazar ve dosyanın yolunu döndürür."""
    # TODO(D6) · Kolay: Raporu rapor.json'a kaydetmek
    # Ne yapacaksınız: report sözlüğünü Türkçe harfleri bozmadan bir JSON dosyasına yazın.
    # Adımlar:
    #   1) Dosyayı yazmak için açın: with open(path, "w", encoding="utf-8") as file:
    #   2) İçine yazın: json.dump(report, file, ensure_ascii=False, indent=2)
    #      ensure_ascii=False olmazsa "ş" harfi dosyaya "ş" diye yazılır.
    #   3) Dosyanın yolunu döndürün: return Path(path)
    # Bitti mi?: tests/test_report.py → test_save_report_keeps_turkish_letters skip'siz geçer.
    return None
