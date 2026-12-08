"""Game Kuis Hitung Cepat berbasis terminal."""

from jawaban import baca_jawaban, periksa_jawaban
from skor import tampilkan_skor
from soal import buat_soal

JUMLAH_SOAL = 5


def main():
    """Menjalankan satu permainan kuis."""
    print("=== KUIS HITUNG CEPAT ===")
    jumlah_benar = 0
    for _ in range(JUMLAH_SOAL):
        teks_soal, jawaban_benar = buat_soal()
        if periksa_jawaban(baca_jawaban(teks_soal), jawaban_benar):
            jumlah_benar += 1
    tampilkan_skor(jumlah_benar, JUMLAH_SOAL)


if __name__ == "__main__":
    main()
