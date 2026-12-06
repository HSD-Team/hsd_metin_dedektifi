# Görevler — Metin Dedektifi

Program çalışıyor ama analizlerin her biri bilerek boş bırakıldı. Her boş parça bir görev.
Herkes bir görev alır; aynı görevi iki kişi almasın.

## 3 adımda başla

1. Projeyi çalıştırın ([README → Nasıl çalıştırılır?](README.md#nasıl-çalıştırılır-windows)) ve `pytest -q` ile testlerin geçtiğini görün.
2. Aşağıdaki tablodan bir görev seçin. Issues sekmesinde o görevin issue'su varsa kendinize atayın; yoksa başlığı görev kodu ve adı olan bir issue açın (ör. `D1: En sık geçen kelimeler`).
3. Kodda görevin etiketini arayın (VS Code: `Ctrl+Shift+F` → `TODO(D1)`). Yorumdaki adımları izleyin.

Görevin testi hazırdır ama `@pytest.mark.skip` ile kapalıdır. Görevi bitirince o satırı silin; test geçiyorsa görev tamamdır.
Dosyada başka skip kalmadıysa en üstteki `import pytest` artık kullanılmaz; `ruff check .` bunu söyler (F401), o satırı da silin.

## Görev tablosu

| Kod | Zorluk | Görev | Dosya |
|---|---|---|---|
| D0 | Kolay | Asıl hikâyeyi eklemek (ortak) | `data/hikaye.txt` |
| D1 | Kolay | En sık geçen 10 kelime | `metin_dedektifi/analyses.py` |
| D2 | Orta | Anagram grupları | `metin_dedektifi/analyses.py` |
| D3 | Kolay | En uzun cümle | `metin_dedektifi/analyses.py` |
| D4 | Kolay | Tahmini okuma süresi | `metin_dedektifi/analyses.py` |
| D5 | Orta | Bir kelimenin geçtiği cümleler | `metin_dedektifi/analyses.py` |
| D6 | Kolay | Raporu `rapor.json`'a kaydetmek | `metin_dedektifi/report.py` |
| D7 | ⭐ Ekstra | Kelime zenginliği | `metin_dedektifi/analyses.py` |

## Görev kartları

### D0 · Asıl hikâye (ortak)
- **Ne?** Telifsiz bir hikâyeyi projeye eklemek. Şimdilik program `data/ornek.txt` adlı kısa bir deneme metniyle çalışıyor.
- **Nasıl?** [Vikikaynak](https://tr.wikisource.org)'ta Ömer Seyfettin'in sayfasından bir hikâye seçin (ör. *Kaşağı*). Metni kopyalayıp `data/hikaye.txt` adıyla kaydedin. Kodlama **UTF-8** olsun (Not Defteri: Farklı Kaydet → Kodlama: UTF-8). İlk satıra hikâyenin adını yazın, sonra bir boş satır bırakın.
- **Bitti mi?** `python main.py data/hikaye.txt` hatasız çalışır ve kelime sayısını yazar.

### D1 · En sık geçen 10 kelime
- **Ne?** Metinde en sık geçen kelimeleri `(kelime, adet)` çiftleri olarak döndürmek. "ve", "bir" gibi kelimeler sayılmaz (`STOPWORDS`).
- **Nerede?** `metin_dedektifi/analyses.py` → `TODO(D1)`
- **Bitti mi?** `test_top_words_*` testleri skip'siz geçer.
- **İpucu:** `Counter` her şeyi sayar; `most_common(10)` en sık 10 taneyi sıralı verir.

### D2 · Anagram grupları
- **Ne?** Aynı harflerden oluşan farklı kelimeleri gruplamak: kara, arka, akar.
- **Nerede?** `metin_dedektifi/analyses.py` → `TODO(D2)`
- **Bitti mi?** `test_anagram_groups_*` testleri skip'siz geçer. Deneme metninde 6 grup çıkar.
- **İpucu:** İki kelimenin harflerini sıralarsanız (`"".join(sorted(kelime))`) anagramlar aynı sonucu verir. Bu sonucu sözlükte anahtar yapın.

### D3 · En uzun cümle
- **Ne?** En çok kelimesi olan cümleyi bulmak.
- **Nerede?** `metin_dedektifi/analyses.py` → `TODO(D3)`
- **Bitti mi?** `test_longest_sentence_*` testleri skip'siz geçer.
- **İpucu:** Cümleler hazır: `sentences(text)`. Eşitlikte ilk cümle kalsın diye karşılaştırmada `>` kullanın.

### D4 · Tahmini okuma süresi
- **Ne?** Dakikada 200 kelime okunduğunu varsayıp süreyi `(dakika, saniye)` olarak döndürmek.
- **Nerede?** `metin_dedektifi/analyses.py` → `TODO(D4)`
- **Bitti mi?** `test_reading_time_*` testleri skip'siz geçer.
- **İpucu:** `divmod(129, 60)` → `(2, 9)`. Hız 0 ya da negatifse `ValueError` fırlatın.

### D5 · Bir kelimenin geçtiği cümleler
- **Ne?** Aranan kelimenin geçtiği cümleleri döndürmek. Büyük/küçük harf fark etmez; "kitap" ararken "kitaplar" sayılmaz.
- **Nerede?** `metin_dedektifi/analyses.py` → `TODO(D5)`
- **Bitti mi?** `test_sentences_with_*` testi skip'siz geçer.
- **İpucu:** `"IŞIK".lower()` yanlış sonuç verir ("işik"). Hazır `turkish_lower` fonksiyonunu kullanın.

### D6 · `rapor.json`
- **Ne?** Raporu, Türkçe harfleri bozmadan bir JSON dosyasına yazmak.
- **Nerede?** `metin_dedektifi/report.py` → `TODO(D6)`
- **Bitti mi?** `test_save_report_keeps_turkish_letters` skip'siz geçer; `python main.py` sonunda "Rapor kaydedildi" yazar.
- **İpucu:** `json.dump(..., ensure_ascii=False, indent=2)`. Dosyayı `encoding="utf-8"` ile açın.

### D7 ⭐ · Kelime zenginliği
- **Ne?** Farklı kelime sayısının toplam kelime sayısına oranını bulmak (0 ile 1 arası).
- **Nerede?** `metin_dedektifi/analyses.py` → `TODO(D7)`
- **Bitti mi?** `test_vocabulary_richness` skip'siz geçer.
- **İpucu:** Farklı kelimeleri saymanın en kısa yolu: `len(set(kelimeler))`.

## Birlikte: son adım

Bütün görevler merge edildikten sonra biriniz `main`'i güncelleyip `python main.py data/hikaye.txt` çalıştırır. Konsol çıktısını ve oluşan `rapor.json`'u son PR'ın açıklamasına ekler. Hikâyenin en sık kelimelerine bakıp grupça yorum yazın: Yazar hangi kelimeleri çok kullanmış?

## PR açarken

```powershell
git switch main
git pull
git switch -c feature/3-d1-en-sik-kelimeler      # feature/<issue-no>-<kisa-ad>
```

Kodu yazıp testin skip satırını sildikten sonra:

```powershell
pytest -q
ruff check .
git add metin_dedektifi tests
git commit -m "feat(D1): en sık geçen kelimeler"
git push -u origin feature/3-d1-en-sik-kelimeler
```

- PR başlığı görev kodu ve adı olsun: `D1: En sık geçen kelimeler`.
- Açıklamaya `Closes #<issue-no>` yazın; merge edilince issue kendiliğinden kapanır.
- Bir grup arkadaşınız onaylayınca **Squash and merge** ile birleştirin.
- PR'ınızda conflict çıkarsa: `git switch main`, `git pull`, `git switch -`, `git merge main`. Çözün, `pytest -q` çalıştırın, sonra commit ve push.
