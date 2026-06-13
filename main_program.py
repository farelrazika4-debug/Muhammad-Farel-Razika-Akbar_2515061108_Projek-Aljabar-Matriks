import farel108 as mm


def main():
    A = mm.input_matriks("A")
    B = mm.input_matriks("B")

    print("\nMatriks A:")
    mm.cetak(A)

    print("\nMatriks B:")
    mm.cetak(B)

    print("\nHasil Penjumlahan A + B:")
    hasil_jumlah = mm.jumlah(A, B)
    mm.cetak(hasil_jumlah)

    print("\nHasil Perkalian A x B:")
    hasil_kali = mm.kali(A, B)
    mm.cetak(hasil_kali)

    print("\nTranspose Matriks A:")
    hasil_transpose_A = mm.transpose(A)
    mm.cetak(hasil_transpose_A)

    print("\nTranspose Matriks B:")
    hasil_transpose_B = mm.transpose(B)
    mm.cetak(hasil_transpose_B)


if __name__ == "__main__":
    main()