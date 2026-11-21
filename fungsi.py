import os

def luas_persegi_pnj(panjang, lebar):
    # fungsi untuk menghitung luas persgi panjang
    print(f"-" * 50)
    print(f"{'Penghitung Luas Persegi Panjang':^50}")
    print(f"-" * 50)

    panjang = int(input("Masukkan panjang: "))
    lebar = int(input("Masukkan lebar: "))
    hasil = panjang * lebar
    print(f"Luas persegi panjang = {hasil}")

def vol_persegi_pnj(panjang, lebar, tinggi):
    # fungsi menghitung vol persgi panjng
    print(f"-" * 50)
    print(f"{'Penghitung Volume Persegi Panjang':^50}")
    print(f"-" * 50)

    panjang = int(input("Masukkan panjang: "))
    lebar = int(input("Masukkan lebar: "))
    tinggi = int(input("Masukkan tinggi: "))
    hasil = panjang * lebar * tinggi
    print(f"Volume prism persegi panjang = {hasil}")

def luas_lingkrn(jari_jari):
    # fungsi menghitung luas linkaran
    print(f"-" * 50)
    print(f"{'Penghitung Luas Lingkaran':^50}")
    print(f"-" * 50)

    jari_jari = float(input("Masukkan jari-jari: "))
    hasil = 3.14 * (jari_jari ** 2)
    print(f"Luas lingkaran = {hasil}")

def vol_bola(jari_jari, tinggi):
    # fungsi menghitung volume bola
    print(f"-" * 50)
    print(f"{'Penghitung Volume Bola':^50}")
    print(f"-" * 50)

    jari_jari = float(input("Masukkan jari-jari: "))
    tinggi = float(input("Masukkan tinggi: "))
    hasil = 4/3 * 3.14 * (jari_jari ** 3)
    print(f"Volume bola = {hasil}")

print(f"-" * 50)
print(f"{'Program Penghitung Luas & Volume':^50}") # judul program

while True:
    print(f"{'-' * 50}")
    print(f"{'Menu':^50}") # menu utama program
    print(f"{'1. Luas Persegi Panjang':<50}")
    print(f"{'2. Volume Prisma Persegi Panjang':<50}")
    print(f"{'3. Luas Lingkaran':<50}")
    print(f"{'4. Volume Bola':<50}")
    print(f"{'5. Keluar Program':<50}")

    pilihan = input("Masukkan pilihan (1-5): ")
    os.system("cls")

    # fungsi - fungsi diatas akan dipanggil berdasarkan pilihan
    if pilihan == "1":
        luas_persegi_pnj(0, 0)
    elif pilihan == "2":
        vol_persegi_pnj(0, 0, 0)
    elif pilihan == "3":
        luas_lingkrn(0)
    elif pilihan == "4":
        vol_bola(0, 0)
    elif pilihan == "5":
        print(f"-" * 50)
        print(f"{'Akhir Dari Program':^50}")
        print(f"{'Terima kasih telah menggunakan program ini.':^50}")
        print(f"-" * 50)
        break
    else:
        print("Pilihan tidak valid. Silakan coba lagi.")