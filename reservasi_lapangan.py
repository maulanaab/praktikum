import os

daftar_lapangan = {
    "1": {"nama": "Lapangan Futsal A", "harga": 100000},
    "2": {"nama": "Lapangan Badminton B", "harga": 50000},
    "3": {"nama": "Lapangan Basket C", "harga": 150000}
}

riwayat_reservasi = []

def tampilkan_lapangan():
    print(f"{'-' * 92}")
    print(f"{'DAFTAR LAPANGAN OLAHRAGA':^92}")
    print(f"{'-' * 92}")
    for kode, info in daftar_lapangan.items():
        print(f"{kode}. {info['nama']} - Rp{info['harga']:,}/jam")

def buat_reservasi():
    tampilkan_lapangan()
    kode = input("\nPilih nomor lapangan (1/2/3): ")
    
    if kode in daftar_lapangan:
        nama_penyewa = input("Masukkan nama penyewa: ")
        status_member = input("Apakah penyewa adalah member? (y/n): ").lower()
        jam_mulai = input("Masukkan jam mulai (contoh: 14:00): ")
        try:
            durasi = int(input("Masukkan durasi sewa (jam): "))
        except:
            print("\n[!] Input durasi tidak valid. Silakan masukkan angka.")
            return
        
        lapangan = daftar_lapangan[kode]
        total_harga = lapangan["harga"] * durasi
        
        if durasi >= 3:
            diskon_durasi = total_harga * 0.10
            ket_durasi = "Diskon Durasi 10% (>= 3 jam)"
        elif durasi == 2:
            diskon_durasi = total_harga * 0.05
            ket_durasi = "Diskon Durasi 5% (2 jam)"
        else:
            diskon_durasi = 0
            ket_durasi = "Tidak ada diskon durasi"
            
        if status_member == "y":
            diskon_member = total_harga * 0.05
            ket_member = "Diskon Member 5%"
            label_status = "Member"
        else:
            diskon_member = 0
            ket_member = "Bukan Member"
            label_status = "Non-Member"
            
        total_diskon = diskon_durasi + diskon_member
        total_bayar = int(total_harga - total_diskon)
        
        data_booking = {
            "penyewa": nama_penyewa,
            "status": label_status,
            "lapangan": lapangan["nama"],
            "jam": jam_mulai,
            "durasi": durasi,
            "total": total_bayar
        }
        riwayat_reservasi.append(data_booking)
        
        print(f"{'-' * 92}")
        print(f"{'STRUK RESERVASI BERHASIL':^92}")
        print(f"{'-' * 92}")
        print(f"Nama Penyewa : {nama_penyewa} ({label_status})")
        print(f"Lapangan     : {lapangan['nama']}")
        print(f"Waktu        : Jam {jam_mulai} ({durasi} jam)")
        print(f"Harga Awal   : Rp{total_harga:,}")
        print(f"Promo Durasi : {ket_durasi} (-Rp{int(diskon_durasi):,})")
        print(f"Promo Member : {ket_member} (-Rp{int(diskon_member):,})")
        print(f"Total Bayar  : Rp{total_bayar:,}")
    else:
        print("\n[!] Kode lapangan tidak valid. Silakan coba lagi.")

def lihat_riwayat():
    print(f"{'-' * 92}")
    print(f"{'RIWAYAT RESERVASI':^92}")
    print(f"{'-' * 92}")
    if not riwayat_reservasi:
        print("Belum ada data reservasi.")
    else:
        for i, data in enumerate(riwayat_reservasi, start=1):
            print(f"{i}. {data['penyewa']} ({data['status']}) | {data['lapangan']} | Jam {data['jam']} ({data['durasi']} jam) | Total: Rp{data['total']:,}")


while True:
    print(f"{'-' * 92}")
    print(f"{'SISTEM RESERVASI & SEWA LAPANGAN OLAHRAGA':^92}")
    print(f"{'-' * 92}")
    print("1. Lihat Daftar & Harga Lapangan")
    print("2. Buat Reservasi Baru")
    print("3. Lihat Riwayat Reservasi")
    print("4. Keluar")
        
    pilihan = input("Pilih menu (1-4): ")
    os.system("cls")
        
    if pilihan == "1":
        tampilkan_lapangan()
    elif pilihan == "2":
        buat_reservasi()
    elif pilihan == "3":
        lihat_riwayat()
    elif pilihan == "4":
        print(f"{'-' * 92}")
        print(f"{'TERIMA KASIH TELAH MENGGUNAKAN SISTEM RESERVASI KAMI!':^92}")
        print(f"{'-' * 92}")
        break
    else:
        print(f"{'-' * 92}")
        print(f"{'[!] Pilihan tidak valid, silakan masukkan angka 1-4.':^92}")
        print(f"{'-' * 92}")
