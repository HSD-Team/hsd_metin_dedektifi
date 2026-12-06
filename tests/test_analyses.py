"""Analiz görevlerinin testleri.

Her görevin testi hazır ama @pytest.mark.skip ile kapalı. Görevi bitirince
testin üstündeki @pytest.mark.skip(...) satırını silin; test geçiyorsa görev tamam.
"""

import pytest

from metin_dedektifi.analyses import (
    anagram_groups,
    longest_sentence,
    reading_time,
    sentences_with,
    top_words,
    vocabulary_richness,
)


@pytest.mark.skip(reason="D1 görevi")
def test_top_words_counts_and_skips_stopwords():
    text = "Kitap ve kalem. Kitap ve defter. Bir kitap, bir kalem."

    assert top_words(text, count=2) == [("kitap", 3), ("kalem", 2)]


@pytest.mark.skip(reason="D1 görevi")
def test_top_words_keeps_text_order_on_ties_and_respects_count():
    text = "elma armut elma armut kiraz"

    assert top_words(text) == [("elma", 2), ("armut", 2), ("kiraz", 1)]
    assert top_words(text, count=1) == [("elma", 2)]


@pytest.mark.skip(reason="D2 görevi")
def test_anagram_groups_finds_groups_in_order():
    text = "Kara bulut, arka bahçe, akar su. Kitap ve katip. Kalem tek başına."

    assert anagram_groups(text) == [["akar", "arka", "kara"], ["katip", "kitap"]]


@pytest.mark.skip(reason="D2 görevi")
def test_anagram_groups_skips_short_words_and_duplicates():
    text = "ilk kil ilk kil"

    assert anagram_groups(text) == [["ilk", "kil"]]
    assert anagram_groups(text, min_length=4) == []


@pytest.mark.skip(reason="D3 görevi")
def test_longest_sentence_counts_words():
    text = "Kısa cümle. Bu cümle biraz daha uzun bir cümle. Orta uzunlukta bir cümle."

    assert longest_sentence(text) == "Bu cümle biraz daha uzun bir cümle."


@pytest.mark.skip(reason="D3 görevi")
def test_longest_sentence_first_wins_on_tie_and_empty_text():
    assert longest_sentence("Bir iki. Üç dört.") == "Bir iki."
    assert longest_sentence("") == ""


@pytest.mark.skip(reason="D4 görevi")
def test_reading_time_returns_minutes_and_seconds():
    text = "kelime " * 430

    assert reading_time(text) == (2, 9)
    assert reading_time(text, words_per_minute=430) == (1, 0)


@pytest.mark.skip(reason="D4 görevi")
def test_reading_time_rejects_non_positive_speed():
    with pytest.raises(ValueError):
        reading_time("bir iki üç", words_per_minute=0)


@pytest.mark.skip(reason="D5 görevi")
def test_sentences_with_ignores_case_and_matches_whole_words():
    text = "Kitap güzel. Kitaplar rafta. Bu KİTAP benim. Işık söndü."

    assert sentences_with(text, "kitap") == ["Kitap güzel.", "Bu KİTAP benim."]
    assert sentences_with(text, "IŞIK") == ["Işık söndü."]
    assert sentences_with(text, "kalem") == []


@pytest.mark.skip(reason="D7 görevi (⭐ ekstra)")
def test_vocabulary_richness():
    assert vocabulary_richness("elma elma armut kiraz") == 0.75
    assert vocabulary_richness("bir bir bir") == 0.33
    assert vocabulary_richness("") == 0.0
