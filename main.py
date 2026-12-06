"""Metin Dedektifi.

Çalıştırmak için:  python main.py                  (data/ornek.txt'i analiz eder)
                   python main.py data/hikaye.txt  (başka bir dosyayı analiz eder)
"""

import sys

from metin_dedektifi.reader import TextFileError, read_text
from metin_dedektifi.report import build_report, print_report, save_report

DEFAULT_FILE = "data/ornek.txt"
REPORT_FILE = "rapor.json"


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_FILE
    try:
        text = read_text(path)
    except TextFileError as error:
        print(f"Hata: {error}")
        sys.exit(1)

    report = build_report(text, source=path)
    print_report(report)

    saved = save_report(report, REPORT_FILE)
    if saved:
        print(f"\nRapor kaydedildi: {saved}")
    else:
        print(f"\n{REPORT_FILE} henüz yazılmıyor (D6 görevi bekliyor).")


if __name__ == "__main__":
    main()
