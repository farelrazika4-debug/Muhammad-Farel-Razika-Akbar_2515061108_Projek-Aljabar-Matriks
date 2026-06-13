def input_matriks(nama):
    print(f"\nMasukkan Matriks {nama}")
    print("Contoh input per baris: 1 2")

    matriks = []

    for i in range(2):
        baris = input(f"Baris ke-{i+1}: ").split()
        baris = [int(angka) for angka in baris]
        matriks.append(baris)

    return matriks


def jumlah(A, B):
    hasil = []

    for i in range(2):
        baris = []
        for j in range(2):
            baris.append(A[i][j] + B[i][j])
        hasil.append(baris)

    return hasil


def kali(A, B):
    hasil = []

    for i in range(2):
        baris = []
        for j in range(2):
            nilai = 0
            for k in range(2):
                nilai += A[i][k] * B[k][j]
            baris.append(nilai)
        hasil.append(baris)

    return hasil


def transpose(A):
    hasil = [
        [A[0][0], A[1][0]],
        [A[0][1], A[1][1]]
    ]

    return hasil


def cetak(matriks):
    for baris in matriks:
        print(baris)