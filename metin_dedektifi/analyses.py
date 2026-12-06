"""Metin analizleri. Her fonksiyon bir görev: TODO(D1) … TODO(D7).

Kurallar:
- Her analiz `text` alır ve sonucu DÖNDÜRÜR; ekrana yazdırmaz. Yazdırma işi report.py'de.
- Kelime ve cümle ayırmak için text_tools'taki words() ve sentences() fonksiyonlarını kullanın.
- Görev bitene kadar fonksiyon boş bir sonuç döndürür; program yine de çalışır.
"""

from collections import Counter  # D1'de kullanacaksınız  # noqa: F401

from metin_dedektifi.text_tools import STOPWORDS, sentences, turkish_lower, words  # noqa: F401


def top_words(text: str, count: int = 10) -> list[tuple[str, int]]:
    """En sık geçen `count` kelimeyi (kelime, adet) çiftleri olarak döndürür.

    STOPWORDS'teki kelimeler ("ve", "bir"…) sayılmaz.
    Adedi eşit olan kelimelerden metinde önce geçen önce gelir.
    Örnek: [("deniz", 9), ("kitap", 8), ...]
    """
    # TODO(D1) · Kolay: En sık geçen 10 kelime
    # Ne yapacaksınız: Kelimeleri sayıp en sık geçenleri döndürün.
    # Adımlar:
    #   1) words(text) ile kelimeleri alın; STOPWORDS içinde olanları atlayın.
    #      (Liste üreteci işinize yarar: [w for w in ... if w not in STOPWORDS])
    #   2) Counter(kelime_listesi) her kelimenin kaç kez geçtiğini sayar.
    #   3) Counter'ın most_common(count) metodu tam istediğimiz listeyi verir; onu döndürün.
    # Bitti mi?: tests/test_analyses.py → test_top_words_* testleri skip'siz geçer.
    return []


def anagram_groups(text: str, min_length: int = 3) -> list[list[str]]:
    """Aynı harflerden oluşan farklı kelimeleri gruplar.

    Örnek: "kara", "arka" ve "akar" aynı harflerden oluşur → ["akar", "arka", "kara"].
    Yalnızca en az iki farklı kelimesi olan gruplar döner.
    Her grubun içi ve grupların sırası alfabetiktir. `min_length`'ten kısa kelimeler atlanır.
    """
    # TODO(D2) · Orta: Anagram grupları
    # Ne yapacaksınız: Harfleri aynı olan kelimeleri bir sözlükte toplayın.
    # Adımlar:
    #   1) Tekrarları atın: unique = set(words(text)). Kısa kelimeleri (len < min_length) atlayın.
    #   2) Sözlük kurun: anahtar, kelimenin harflerinin sıralı hâli; değer, o harflerden oluşan
    #      kelimelerin listesi. "kara" için anahtar: "".join(sorted("kara")) → "aakr"
    #      Anahtar sözlükte yoksa önce boş liste koyun, sonra kelimeyi ekleyin.
    #   3) 2 ya da daha fazla kelimesi olan grupları alın ve her birini sorted() ile sıralayın.
    #   4) Grup listesini de sıralayıp döndürün: return sorted(result)
    # Bitti mi?: test_anagram_groups_* testleri skip'siz geçer.
    return []


def longest_sentence(text: str) -> str:
    """En çok kelimesi olan cümleyi döndürür. Eşitlikte önce geçen kazanır. Metin boşsa ""."""
    # TODO(D3) · Kolay: En uzun cümle
    # Ne yapacaksınız: Cümleleri tek tek gezip en çok kelimesi olanı bulun.
    # Adımlar:
    #   1) for sentence in sentences(text): ... döngüsü kurun.
    #   2) Cümlenin kelime sayısı: len(words(sentence))
    #   3) En uzun cümleyi ve kelime sayısını iki değişkende tutun. Yalnızca DAHA uzun bir
    #      cümle gelince değiştirin (> kullanın, >= değil); böylece eşitlikte ilk cümle kalır.
    # Bitti mi?: test_longest_sentence_* testleri skip'siz geçer.
    return ""


def reading_time(text: str, words_per_minute: int = 200) -> tuple[int, int]:
    """Tahmini okuma süresini (dakika, saniye) olarak döndürür.

    Toplam saniye = kelime sayısı × 60 / words_per_minute, en yakın tam sayıya yuvarlanır.
    Örnek: 430 kelime, dakikada 200 kelime → 129 saniye → (2, 9)
    words_per_minute 0 ya da negatifse ValueError fırlatır.
    """
    # TODO(D4) · Kolay: Tahmini okuma süresi
    # Ne yapacaksınız: Kelime sayısından okuma süresini hesaplayın.
    # Adımlar:
    #   1) words_per_minute <= 0 ise: raise ValueError("Dakikadaki kelime sayısı pozitif olmalı")
    #   2) Toplam saniyeyi hesaplayıp round() ile yuvarlayın.
    #   3) divmod(toplam_saniye, 60) size (dakika, saniye) ikilisini verir; onu döndürün.
    # Bitti mi?: test_reading_time_* testleri skip'siz geçer.
    return (0, 0)


def sentences_with(text: str, word: str) -> list[str]:
    """`word` kelimesinin geçtiği cümleleri metindeki sırasıyla döndürür.

    Büyük/küçük harf fark etmez: "Kitap" = "kitap", "IŞIK" = "ışık".
    Kelime tam eşleşmeli: "kitap" ararken "kitaplar" sayılmaz.
    """
    # TODO(D5) · Orta: Bir kelimenin geçtiği cümleler
    # Ne yapacaksınız: Aranan kelime, cümlenin kelimeleri arasındaysa cümleyi listeye ekleyin.
    # Adımlar:
    #   1) Aranan kelimeyi küçültün: target = turkish_lower(word)  (word.lower() "I"yı bozar)
    #   2) Her cümle için words(sentence) listesine bakın: target bu listede mi? (in)
    #   3) Eşleşen cümleleri bir listede toplayıp döndürün.
    #   ⭐ Bitince aynı işi tek satırlık bir liste üreteciyle yazmayı deneyin.
    # Bitti mi?: test_sentences_with_* testleri skip'siz geçer.
    return []


def vocabulary_richness(text: str) -> float:
    """Farklı kelime sayısının toplam kelime sayısına oranı, 2 basamağa yuvarlanmış.

    Örnek: "elma elma armut kiraz" → 3 farklı / 4 kelime → 0.75. Metin boşsa 0.0.
    Bütün kelimeler sayılır; STOPWORDS burada atılmaz.
    """
    # TODO(D7) · ⭐ Ekstra: Kelime zenginliği
    # Ne yapacaksınız: Toplam kelimeyi ve farklı kelimeyi sayıp oranı bulun.
    # Adımlar:
    #   1) all_words = words(text); liste boşsa 0.0 döndürün.
    #   2) Farklı kelime sayısı: len(set(all_words))
    #   3) round(oran, 2) döndürün.
    # Bitti mi?: test_vocabulary_richness testi skip'siz geçer.
    return 0.0
