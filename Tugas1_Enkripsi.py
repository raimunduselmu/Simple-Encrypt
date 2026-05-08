KUNCI = 17

def enkripsi_semua(teks):
    hasil = ""
    for karakter in teks:
        kode_ascii = ord(karakter)
        # 32 sampai 126 adalah rentang karakter keyboard (huruf, angka, simbol, spasi)
        if 32 <= kode_ascii <= 126:
            # Ubah ke skala 0-94, geser, modulo 95, kembalikan ke skala ASCII (ditambah 32)
            baru = (kode_ascii - 32 + KUNCI) % 95 + 32
            hasil += chr(baru)
        else:
            # Karakter khusus di luar keyboard (seperti enter/tab) tidak diubah
            hasil += karakter
    return hasil

def dekripsi_semua(teks):
    hasil = ""
    for karakter in teks:
        kode_ascii = ord(karakter)
        if 32 <= kode_ascii <= 126:
            # Kebalikannya, geser mundur (dikurangi KUNCI)
            baru = (kode_ascii - 32 - KUNCI) % 95 + 32
            hasil += chr(baru)
        else:
            hasil += karakter
    return hasil

# --- Bagian Menu Utama ---
while True:
    print("\n" + "="*35)
    print(" PROGRAM KRIPTOGRAFI MULTI-KARAKTER ")
    print("="*35)
    print("1. Enkripsi (Teks + Angka + Simbol)")
    print("2. Dekripsi (Teks + Angka + Simbol)")
    print("3. Keluar")
    
    pilihan = input("Pilih menu (1/2/3): ")

    if pilihan == '1':
        kata = input("\nMasukkan input yang ingin di-enkripsi: ")
        print(f"Hasil Enkripsi: {enkripsi_semua(kata)}")
    
    elif pilihan == '2':
        kata = input("Masukkan input yang ingin di-dekripsi: ")
        print(f"Hasil Dekripsi: {dekripsi_semua(kata)}")
    
    elif pilihan == '3':
        print("Terima kasih! Program selesai.")
        break
    
    else:
        print("Pilihan tidak valid, silakan coba lagi.")