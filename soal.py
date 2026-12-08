"""Fitur membuat soal hitungan acak."""

import random

ANGKA_MINIMUM = 1
ANGKA_MAKSIMUM = 10


def buat_soal():
    """Membuat satu soal. Mengembalikan (teks soal, jawaban benar)."""
    angka_pertama = random.randint(ANGKA_MINIMUM, ANGKA_MAKSIMUM)
    angka_kedua = random.randint(ANGKA_MINIMUM, ANGKA_MAKSIMUM)
    operator = random.choice(["+", "-", "x"])

    if operator == "+":
        jawaban = angka_pertama + angka_kedua
    elif operator == "-":
        jawaban = angka_pertama - angka_kedua
    else:
        jawaban = angka_pertama * angka_kedua

    return f"{angka_pertama} {operator} {angka_kedua}", jawaban
