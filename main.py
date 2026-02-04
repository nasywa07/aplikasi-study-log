catatan = []
target_harian = 0  # Target belajar dalam menit

def tambah_catatan():
    """Menambah catatan belajar baru"""
    print("\n--- Tambah Catatan Belajar ---")
    mapel = input("Nama mapel: ").strip()
    topik = input("Topik yang dipelajari: ").strip()
    
    while True:
        try:
            durasi = int(input("Durasi belajar (menit): "))
            if durasi <= 0:
                print("Durasi harus lebih dari 0 menit!")
                continue
            break
        except ValueError:
            print("Masukkan angka yang valid!")
    
    # Menyimpan ke dalam list dengan struktur dictionary (mudah dipahami)
    data_catatan = {
        "mapel": mapel,
        "topik": topik,
        "durasi": durasi
    }
    catatan.append(data_catatan)
    print(f"✓ Catatan berhasil disimpan!\n")

def lihat_catatan():
    """Menampilkan semua catatan belajar dengan rapi"""
    print("\n--- Daftar Catatan Belajar ---")
    
    if not catatan:
        print("Belum ada catatan belajar. Mulai belajar sekarang!")
        return
    
    for index, data in enumerate(catatan, 1):
        print(f"\n{index}. {data['mapel']}")
        print(f"   Topik: {data['topik']}")
        print(f"   Durasi: {data['durasi']} menit")
    
    print()

def total_waktu():
    """Menghitung total durasi belajar dari semua catatan"""
    if not catatan:
        print("\nBelum ada catatan belajar.")
        return
    
    total_durasi = sum(data["durasi"] for data in catatan)
    jam = total_durasi // 60
    menit = total_durasi % 60
    
    print(f"\n--- Total Waktu Belajar ---")
    print(f"Total: {total_durasi} menit ({jam}j {menit}m)")
    
    if target_harian > 0:
        if total_durasi >= target_harian:
            print(f"✓ Target harian ({target_harian} menit) sudah tercapai!")
        else:
            kekurangan = target_harian - total_durasi
            print(f"Target harian: {target_harian} menit")
            print(f"Masih kurang: {kekurangan} menit\n")
    else:
        print()

def set_target_harian():
    """Mengatur target belajar harian (fitur pengembangan)"""
    global target_harian
    print("\n--- Set Target Harian ---")
    
    while True:
        try:
            target = int(input("Target belajar harian (menit): "))
            if target <= 0:
                print("Target harus lebih dari 0 menit!")
                continue
            target_harian = target
            print(f"✓ Target {target} menit berhasil diatur!\n")
            break
        except ValueError:
            print("Masukkan angka yang valid!")

def menu():
    print("\n=== Study Log App ===")
    print("1. Tambah catatan belajar")
    print("2. Lihat catatan belajar")
    print("3. Total waktu belajar")
    print("4. Set target harian")
    print("5. Keluar")

while True:
    menu()
    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tambah_catatan()
    elif pilihan == "2":
        lihat_catatan()
    elif pilihan == "3":
        total_waktu()
    elif pilihan == "4":
        set_target_harian()
    elif pilihan == "5":
        print("Terima kasih, terus semangat belajar!")
        break
    else:
        print("Pilihan tidak valid")