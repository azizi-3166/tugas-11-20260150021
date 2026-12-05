# ===== Variabel Global =====
# Set kata positif dan negatif (untuk analisis sentimen)
kata_positif = {"keren", "bagus", "suka", "cepat", "membantu"}
kata_negatif = {"lambat", "jelek", "error", "rusak", "membosankan"}

# List untuk menyimpan ulasan yang sudah bersih (database ulasan)
daftar_ulasan = []


# ===== Fitur 1: Input & Validasi Ulasan =====
def input_ulasan():
    print("\n=== INPUT ULASAN ===")
    ulasan = input("Masukkan kalimat ulasan: ")

    # Cleaning dengan string methods
    ulasan = ulasan.strip()   # hapus spasi di awal/akhir
    ulasan = ulasan.lower()   # ubah ke huruf kecil

    # hapus tanda baca ! ? . ,
    ulasan = ulasan.replace("!", "")
    ulasan = ulasan.replace("?", "")
    ulasan = ulasan.replace(".", "")
    ulasan = ulasan.replace(",", "")

    # Validasi: tidak boleh kosong setelah dibersihkan
    if ulasan == "":
        print("Error: ulasan kosong, data tidak disimpan!")
    else:
        daftar_ulasan.append(ulasan)
        print("Ulasan berhasil disimpan!")
        print("Hasil cleaning:", ulasan)


# ===== Fitur 2: Analisis Sentimen Sederhana =====
def analisis_sentimen():
    print("\n=== ANALISIS SENTIMEN ===")

    if len(daftar_ulasan) == 0:
        print("Belum ada ulasan. Silakan input ulasan dulu (menu 1).")
        return

    skor_positif = 0
    skor_negatif = 0

    # looping setiap ulasan di list
    for ulasan in daftar_ulasan:
        kata_kata = ulasan.split()  # pecah jadi kata
        for kata in kata_kata:
            if kata in kata_positif:
                skor_positif += 1
            if kata in kata_negatif:
                skor_negatif += 1

    print("Skor positif:", skor_positif)
    print("Skor negatif:", skor_negatif)

    if skor_positif > skor_negatif:
        print("Ulasan cenderung POSITIF")
    elif skor_negatif > skor_positif:
        print("Ulasan cenderung NEGATIF")
    else:
        print("Ulasan cenderung NETRAL (skor sama)")


# ===== Fitur 3: Kata Paling Sering Muncul =====
def kata_terpopuler():
    print("\n=== KATA PALING SERING MUNCUL ===")

    if len(daftar_ulasan) == 0:
        print("Belum ada ulasan. Silakan input ulasan dulu (menu 1).")
        return

    # gabungkan semua ulasan jadi satu string panjang
    teks_gabungan = " ".join(daftar_ulasan)
    kata_kata = teks_gabungan.split()

    # hitung frekuensi pakai dictionary
    frekuensi = {}
    for kata in kata_kata:
        if kata in frekuensi:
            frekuensi[kata] += 1
        else:
            frekuensi[kata] = 1

    # urutkan dari yang paling sering muncul
    hasil_urut = sorted(frekuensi.items(), key=lambda x: x[1], reverse=True)

    print("Top 3 kata terpopuler:")
    nomor = 1
    for kata, jumlah in hasil_urut[:3]:
        print(str(nomor) + ".", kata, "->", jumlah, "kali")
        nomor += 1


# ===== Fitur 4: Cek Keunikan Kata =====
def cek_keunikan():
    print("\n=== CEK KEUNIKAN KATA ===")

    if len(daftar_ulasan) == 0:
        print("Belum ada ulasan. Silakan input ulasan dulu (menu 1).")
        return

    teks_gabungan = " ".join(daftar_ulasan)
    daftar_kata = teks_gabungan.split()

    total_kata = len(daftar_kata)
    total_unik = len(set(daftar_kata))

    print("Total jumlah kata :", total_kata)
    print("Total kata unik   :", total_unik)


# ===== Menu Utama =====
def tampilkan_menu():
    print("\n==============================")
    print("   ANALISIS ULASAN APLIKASI")
    print("==============================")
    print("1. Input & Validasi Ulasan")
    print("2. Analisis Sentimen")
    print("3. Kata Paling Sering Muncul")
    print("4. Cek Keunikan Kata")
    print("5. Keluar")


def main():
    while True:
        tampilkan_menu()

        # error handling kalau input bukan angka
        try:
            pilihan = int(input("Pilih menu (1-5): "))
        except ValueError:
            print("Error: masukkan angka 1-5 saja!")
            continue

        if pilihan == 1:
            input_ulasan()
        elif pilihan == 2:
            analisis_sentimen()
        elif pilihan == 3:
            kata_terpopuler()
        elif pilihan == 4:
            cek_keunikan()
        elif pilihan == 5:
            print("\nTerima kasih sudah menggunakan program ini. Sampai jumpa!")
            break
        else:
            print("Pilihan tidak ada, pilih angka 1-5!")


# jalankan program
main()