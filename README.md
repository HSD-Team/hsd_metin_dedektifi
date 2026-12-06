# Metin Dedektifi

HSD Backend · 3. hafta ekip projesi. Bir hikâyeyi analiz eden komut satırı programı: en sık geçen kelimeler, anagram grupları, en uzun cümle, okuma süresi… Bütün sonuçlar tek bir `rapor.json` dosyasında birleşir.

Bu proje **bilerek eksik**: program çalışıyor ama analizlerin her biri bir görev olarak boş bırakıldı. Herkes bir görev alır ve kendi PR'ı ile ekler.

- Görevler: [GOREVLER.md](GOREVLER.md)
- Bu hafta öğrendiklerimiz: liste, küme, sözlük, `Counter`, dosya okuma/yazma, JSON, hatalar, modüller

## Nasıl çalıştırılır? (Windows)

Python 3.12 ya da üstü gerekir. Proje klasöründe sırayla:

```powershell
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

macOS/Linux'ta farklı olan satır: `source .venv/bin/activate`.

Başka bir metni analiz etmek için dosyanın yolunu yazın: `python main.py data/hikaye.txt`

## Testler

```powershell
pytest -q
ruff check .
```

Görevlerin testleri hazırdır ama `@pytest.mark.skip` ile kapalıdır. Görevi bitirince testin üstündeki o satırı silersiniz; test geçiyorsa görev tamamdır.

## Şu anki çıktı

Görevler yapılmadan program şunu yazar:

```text
=== Metin Dedektifi: data/ornek.txt ===
Kelime sayısı: 297
Okuma süresi: — (D4 görevi bekliyor)
En sık geçen kelimeler:
  — (D1 görevi bekliyor)
Anagram grupları: — (D2 görevi bekliyor)
En uzun cümle: — (D3 görevi bekliyor)
Kelime zenginliği: — (D7 ⭐ görevi bekliyor)

rapor.json henüz yazılmıyor (D6 görevi bekliyor).
```

## Hedef: bütün görevler bitince

```text
=== Metin Dedektifi: data/ornek.txt ===
Kelime sayısı: 297
Okuma süresi: 1 dk 29 sn
En sık geçen kelimeler:
   1. deniz (9)
   2. kitap (8)
   3. ilk (3)
   4. kulüp (3)
   5. vardı (3)
   6. yeni (3)
   7. katip (3)
   8. dedi (3)
   9. elif (3)
  10. kitabı (3)
Anagram grupları: akar, arka, kara · amel, elma · aşk, kaş · ilk, kil · kalp, plak · katip, kitap
En uzun cümle: "Deniz kar tanelerine bakarken bir şey fark etti: kulüp ona yalnızca kitap değil, yeni arkadaşlar da kazandırmıştı."
Kelime zenginliği: 0.72

Rapor kaydedildi: rapor.json
```

## Klasörler

```
main.py                      programın başladığı yer; yalnızca fonksiyonları çağırır
metin_dedektifi/
  reader.py                  dosyayı okur (hazır)
  text_tools.py              kelime ve cümle ayırır, Türkçe küçük harf (hazır)
  analyses.py                analizler → D1, D2, D3, D4, D5, D7
  report.py                  raporu birleştirir ve yazdırır; kaydetme → D6
data/
  ornek.txt                  deneme metni
  hikaye.txt                 asıl hikâye → D0 ile eklenecek
tests/                       testler
```

## Kurallar

- Analiz fonksiyonları ekrana yazdırmaz, sonucu **döndürür**. Yazdırma işi `report.py`'de.
- Kelime ve cümle ayırmak için `text_tools.py`'deki hazır fonksiyonları kullanın: `words`, `sentences`, `turkish_lower`.
- Dosya okurken ve yazarken her zaman `encoding="utf-8"` yazın; yoksa Türkçe harfler bozulur.
- Kod İngilizce (fonksiyon ve değişken adları), açıklamalar ve commit mesajları Türkçe.
