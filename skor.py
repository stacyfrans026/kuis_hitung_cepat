"""Fitur menghitung dan menampilkan skor."""

SKOR_MAKSIMUM = 100
BATAS_HEBAT = 80
BATAS_BAIK = 60


def hitung_skor(jumlah_benar, jumlah_soal):
    """Menghitung skor dalam skala 0 sampai 100."""
    return round(jumlah_benar / jumlah_soal * SKOR_MAKSIMUM)


def tampilkan_skor(jumlah_benar, jumlah_soal):
    """Menampilkan skor akhir beserta komentar."""
    skor = hitung_skor(jumlah_benar, jumlah_soal)
    if skor >= BATAS_HEBAT:
        komentar = "Hebat!"
    elif skor >= BATAS_BAIK:
        komentar = "Bagus."
    else:
        komentar = "Ayo berlatih lagi."
    print(f"\nBenar {jumlah_benar} dari {jumlah_soal}. Skor: {skor}. {komentar}")
