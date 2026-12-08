"""Fitur membaca dan memeriksa jawaban pemain."""


def baca_jawaban(teks_soal):
    """Meminta jawaban sampai pemain memasukkan bilangan bulat."""
    while True:
        try:
            return int(input(f"{teks_soal} = "))
        except ValueError:
            print("Masukkan angka.")


def periksa_jawaban(jawaban_pemain, jawaban_benar):
    """Menampilkan hasil dan mengembalikan True jika jawaban benar."""
    if jawaban_pemain == jawaban_benar:
        print("Benar!")
        return True
    print(f"Salah. Jawabannya {jawaban_benar}.")
    return False
