"""Hazır yardımcıların testleri. Bunlar baştan beri açıktır ve geçer."""

from metin_dedektifi.text_tools import sentences, turkish_lower, words


def test_turkish_lower_handles_dotted_and_dotless_i():
    assert turkish_lower("IŞIK İZMİR") == "ışık izmir"


def test_words_are_lowercase_and_skip_numbers_and_punctuation():
    assert words("Ankara'da 3 KİTAP, 2 kalem!") == ["ankara", "kitap", "kalem"]


def test_sentences_split_on_end_marks():
    assert sentences("Bir. İki! Üç? Dört…") == ["Bir.", "İki!", "Üç?", "Dört…"]


def test_sentences_keep_quotes_and_split_paragraphs():
    text = 'Başlık\n\nİlan şöyleydi: "Gel!" Deniz güldü.\nSonra gitti.'
    assert sentences(text) == [
        "Başlık",
        'İlan şöyleydi: "Gel!"',
        "Deniz güldü.",
        "Sonra gitti.",
    ]
