"""Mini Project Struktur Data - Perpustakaan Mini"""

# ARRAY 1D: daftar buku (status: tersedia True / dipinjam False)
daftar_buku = [
    {"id": "B001", "judul": "Algoritma dan Pemrograman", "pengarang": "Rinaldi Munir", "tahun": 2016, "tersedia": True},
    {"id": "B002", "judul": "Laskar Pelangi", "pengarang": "Andrea Hirata", "tahun": 2005, "tersedia": True},
    {"id": "B003", "judul": "Struktur Data dengan Python", "pengarang": "Budi Raharjo", "tahun": 2019, "tersedia": False},
    {"id": "B004", "judul": "Bumi Manusia", "pengarang": "Pramoedya Ananta Toer", "tahun": 1980, "tersedia": True},
    {"id": "B005", "judul": "Basis Data", "pengarang": "Abdul Kadir", "tahun": 2014, "tersedia": True},
]
counter_id = len(daftar_buku)

# ARRAY 2D: denah rak 3 baris x 4 kolom (isi: ID buku / None)
rak_buku = [[None] * 4 for _ in range(3)]


def tampilkan_tabel(list_buku):
    print(f"\n{'ID':<6}{'Judul':<30}{'Pengarang':<24}{'Tahun':<7}Status")
    for buku in list_buku:
        status = "Tersedia" if buku["tersedia"] else "Dipinjam"
        print(f"{buku['id']:<6}{buku['judul']:<30}{buku['pengarang']:<24}{buku['tahun']:<7}{status}")


# ---------- Operasi Array 1D & 2D ----------
def taruh_di_rak(id_buku):
    for baris in rak_buku:  # O(baris x kolom)
        if None in baris:
            baris[baris.index(None)] = id_buku
            return True
    print("Rak penuh, buku tetap tercatat.")
    return False


def tambah_buku():
    global counter_id
    judul = input("Judul: ").strip()
    pengarang = input("Pengarang: ").strip()
    tahun = input("Tahun: ").strip()
    if judul == "" or pengarang == "":
        return print("Judul dan pengarang tidak boleh kosong.")
    if not tahun.isdecimal():
        return print("Tahun harus angka.")

    counter_id += 1
    id_baru = f"B{counter_id:03d}"
    daftar_buku.append({"id": id_baru, "judul": judul, "pengarang": pengarang,
                        "tahun": int(tahun), "tersedia": True})
    taruh_di_rak(id_baru)
    print("Buku ditambahkan.")


def hapus_buku():
    id_cari = input("ID buku: ").upper().strip()
    for i, buku in enumerate(daftar_buku):  # O(n)
        if buku["id"] == id_cari:
            daftar_buku.pop(i)
            for baris in rak_buku:
                if id_cari in baris:
                    baris[baris.index(id_cari)] = None
            return print("Buku dihapus.")
    print("ID tidak ditemukan.")


def ubah_status_pinjam():
    id_cari = input("ID buku: ").upper().strip()
    for buku in daftar_buku:
        if buku["id"] == id_cari:
            buku["tersedia"] = not buku["tersedia"]
            status_teks = "Tersedia" if buku["tersedia"] else "Dipinjam"
            return print("Status sekarang:", status_teks)
    print("ID tidak ditemukan.")


def tampilkan_rak():
    for i, baris in enumerate(rak_buku, 1):
        print(f"Rak {i}:", "  ".join(f"{buku_id or '[kosong]':<9}" for buku_id in baris))


# ---------- Algoritma Searching ----------
def linear_search(list_buku, kata_kunci):
    """Best O(1) | Average O(n) | Worst O(n)"""
    hasil_pencarian, jumlah_langkah = [], 0
    for buku in list_buku:
        jumlah_langkah += 1
        if kata_kunci.lower() in buku["judul"].lower():
            hasil_pencarian.append(buku)
    return hasil_pencarian, jumlah_langkah


def binary_search_iteratif(list_buku, id_cari):
    """Data harus terurut. Best O(1) | Average & Worst O(log n)"""
    kiri, kanan, jumlah_langkah = 0, len(list_buku) - 1, 0
    while kiri <= kanan:
        jumlah_langkah += 1
        tengah = (kiri + kanan) // 2
        if list_buku[tengah]["id"] == id_cari:
            return tengah, jumlah_langkah
        if list_buku[tengah]["id"] < id_cari:
            kiri = tengah + 1
        else:
            kanan = tengah - 1
    return -1, jumlah_langkah


def binary_search_rekursif(list_buku, id_cari, kiri, kanan):
    if kiri > kanan:  # base case: tidak ketemu
        return -1
    tengah = (kiri + kanan) // 2
    if list_buku[tengah]["id"] == id_cari:  # base case: ketemu
        return tengah
    if list_buku[tengah]["id"] < id_cari:
        return binary_search_rekursif(list_buku, id_cari, tengah + 1, kanan)
    return binary_search_rekursif(list_buku, id_cari, kiri, tengah - 1)


# ---------- Algoritma Sorting ----------
def bubble_sort(list_buku, kunci_urut):
    """Best O(n) | Average & Worst O(n^2)"""
    n = len(list_buku)
    for i in range(n - 1):
        ada_perubahan = False
        for j in range(n - 1 - i):
            if list_buku[j][kunci_urut] > list_buku[j + 1][kunci_urut]:
                list_buku[j], list_buku[j + 1] = list_buku[j + 1], list_buku[j]
                ada_perubahan = True
        if not ada_perubahan:
            break


def selection_sort(list_buku, kunci_urut):
    """Best, Average, Worst O(n^2)"""
    n = len(list_buku)
    for i in range(n - 1):
        indeks_min = i
        for j in range(i + 1, n):
            if list_buku[j][kunci_urut] < list_buku[indeks_min][kunci_urut]:
                indeks_min = j
        list_buku[i], list_buku[indeks_min] = list_buku[indeks_min], list_buku[i]


# ---------- Algoritma Rekursif ----------
def hitung_buku_tersedia(list_buku, indeks=0):
    """Base case: indeks == len(list_buku). Time complexity O(n)"""
    if indeks == len(list_buku):
        return 0
    poin = 1 if list_buku[indeks]["tersedia"] else 0
    return poin + hitung_buku_tersedia(list_buku, indeks + 1)


def tampilkan_buku_rekursif(list_buku, indeks=0):
    if indeks < len(list_buku):
        print(f"{indeks + 1}. {list_buku[indeks]['judul']}")
        tampilkan_buku_rekursif(list_buku, indeks + 1)


# ---------- Manajemen Menu ----------
def menu_cari_berdasarkan_judul():
    kata_kunci = input("Kata kunci judul: ")
    hasil, langkah = linear_search(daftar_buku, kata_kunci)
    tampilkan_tabel(hasil) if hasil else print("Tidak ditemukan.")
    print(f"Langkah pencarian: {langkah} (O(n))")


def menu_cari_berdasarkan_id():
    id_cari = input("ID buku: ").upper().strip()
    salinan_buku = daftar_buku[:]  # salinan diurutkan dulu agar binary search valid
    bubble_sort(salinan_buku, "id")

    idx_iteratif, langkah = binary_search_iteratif(salinan_buku, id_cari)
    idx_rekursif = binary_search_rekursif(salinan_buku, id_cari, 0, len(salinan_buku) - 1)

    tampilkan_tabel([salinan_buku[idx_iteratif]]) if idx_iteratif != -1 else print("Tidak ditemukan.")
    print(f"Langkah: {langkah} (O(log n)) | Hasil rekursif valid: {idx_iteratif == idx_rekursif}")


def menu_urutkan_buku():
    kunci_urut = {"1": "judul", "2": "tahun", "3": "id"}.get(input("Urut berdasarkan (1.Judul 2.Tahun 3.ID): "))
    fungsi_sorting = {"1": bubble_sort, "2": selection_sort}.get(input("Pilih algoritma (1.Bubble Sort 2.Selection Sort): "))
    if kunci_urut and fungsi_sorting:
        fungsi_sorting(daftar_buku, kunci_urut)
        tampilkan_tabel(daftar_buku)
    else:
        print("Pilihan tidak valid.")


def menu_fitur_rekursif():
    total_tersedia = hitung_buku_tersedia(daftar_buku)
    print(f"Buku tersedia: {total_tersedia} dari {len(daftar_buku)}")
    tampilkan_buku_rekursif(daftar_buku)


def menu_tampilkan_semua():
    tampilkan_tabel(daftar_buku)


# Project UAS DARI SINI

# ---------- Linked List untuk Queue ----------
# Node dipakai sebagai tempat menyimpan data antrean.
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Queue (FIFO) dibuat dari Linked List.
# front = depan (yang keluar duluan), rear = belakang (tempat masuk).
class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def kosong(self):
        return self.front is None

    def enqueue(self, data):  # O(1)
        node_baru = Node(data)

        if self.rear is None:
            self.front = self.rear = node_baru
        else:
            self.rear.next = node_baru
            self.rear = node_baru

    def dequeue(self):  # O(1)
        if self.front is None:
            return None

        data = self.front.data
        self.front = self.front.next

        if self.front is None:
            self.rear = None

        return data

    def ke_list(self):  # telusuri node dari front sampai akhir, O(n)
        hasil = []
        bantu = self.front
        while bantu is not None:
            hasil.append(bantu.data)
            bantu = bantu.next
        return hasil


antrean_pinjam = Queue()


def menu_antrean():
    while True:
        print("\n=== QUEUE PEMINJAMAN ===")
        print("1. Enqueue (Tambah antrean)")
        print("2. Dequeue (Layani antrean)")
        print("3. Display (Lihat antrean)")
        print("0. Kembali")

        pilih = input("Pilih menu: ").strip()

        if pilih == "1":
            nama = input("Nama peminjam: ").strip()
            id_buku = input("ID buku: ").upper().strip()

            buku_ada = None
            for buku in daftar_buku:
                if buku["id"] == id_buku:
                    buku_ada = buku
                    break

            sudah_dalam_antrean = False
            for data in antrean_pinjam.ke_list():
                if data["id"] == id_buku:
                    sudah_dalam_antrean = True

            if nama == "":
                print("Nama peminjam tidak boleh kosong.")
            elif buku_ada is None:
                print("ID buku tidak ditemukan.")
            elif not buku_ada["tersedia"]:
                print("Buku sedang dipinjam.")
            elif sudah_dalam_antrean:
                print("Buku sudah masuk dalam antrean.")
            else:
                antrean_pinjam.enqueue({"nama": nama, "id": id_buku})
                print("Berhasil masuk antrean.")

        elif pilih == "2":
            data = antrean_pinjam.dequeue()

            if data is None:
                print("Antrean masih kosong.")
            else:
                buku_ditemukan = False

                for buku in daftar_buku:
                    if buku["id"] == data["id"]:
                        buku_ditemukan = True

                        if buku["tersedia"]:
                            buku["tersedia"] = False
                            print(f"{data['nama']} dilayani untuk meminjam {buku['judul']}.")
                        else:
                            print(f"Peminjaman gagal. Buku {buku['judul']} sedang dipinjam.")

                        break

                if not buku_ditemukan:
                    print("Peminjaman gagal. Buku sudah tidak terdaftar.")

        elif pilih == "3":
            daftar = antrean_pinjam.ke_list()
            if len(daftar) == 0:
                print("Belum ada antrean peminjaman.")
            else:
                print("\n=== ANTREAN PEMINJAMAN ===")
                no = 1
                for data in daftar:
                    print(f"{no}. {data['nama']} - {data['id']}")
                    no += 1

        elif pilih == "0":
            break

        else:
            print("Pilihan tidak valid.")


# ---------- Maps (Dictionary) ----------
# ID buku menjadi Key, sedangkan informasi buku menjadi Value.
def buat_maps_buku():
    data_buku = {}
    for buku in daftar_buku:
        data_buku[buku["id"]] = {
            "judul": buku["judul"],
            "pengarang": buku["pengarang"],
            "tahun": buku["tahun"],
            "tersedia": buku["tersedia"]
        }
    return data_buku


# Nama pengarang (huruf kecil) menjadi Key, value-nya daftar ID buku.
def buat_maps_pengarang():
    data_pengarang = {}
    for buku in daftar_buku:
        nama = buku["pengarang"].lower()
        if nama not in data_pengarang:
            data_pengarang[nama] = []
        data_pengarang[nama].append(buku["id"])
    return data_pengarang


def menu_maps():
    while True:
        # dibuat ulang tiap masuk menu supaya sesuai dengan daftar_buku terbaru
        data_buku = buat_maps_buku()
        data_pengarang = buat_maps_pengarang()

        print("\n=== DATA BUKU (MAPS / DICTIONARY) ===")
        print("1. Tampilkan semua data")
        print("2. Cari data berdasarkan ID")
        print("3. Cari data berdasarkan pengarang")
        print("0. Kembali")
        pilih = input("Pilih menu: ").strip()

        if pilih == "1":
            if not data_buku:
                print("Data buku kosong.")
            else:
                for id_buku, info in data_buku.items():
                    status = "Tersedia" if info["tersedia"] else "Dipinjam"
                    print(f"\nID        : {id_buku}")
                    print(f"Judul     : {info['judul']}")
                    print(f"Pengarang : {info['pengarang']}")
                    print(f"Tahun     : {info['tahun']}")
                    print(f"Status    : {status}")

        elif pilih == "2":
            id_cari = input("Masukkan ID buku: ").upper().strip()
            # cari lewat key, rata-rata O(1)
            if id_cari in data_buku:
                info = data_buku[id_cari]
                print("\nData buku ditemukan:")
                print("ID        :", id_cari)
                print("Judul     :", info["judul"])
                print("Pengarang :", info["pengarang"])
                print("Tahun     :", info["tahun"])
                print("Status    :", "Tersedia" if info["tersedia"] else "Dipinjam")
            else:
                print("ID buku tidak ditemukan.")
            print("Langkah pencarian: 1 lookup (O(1) rata-rata)")

        elif pilih == "3":
            nama = input("Nama pengarang: ").lower().strip()
            hasil_id = []

            if nama in data_pengarang:
                hasil_id = data_pengarang[nama]  # nama persis sama, lewat key
            elif nama != "":
                for kunci in data_pengarang:  # kalau tidak persis, cari yang mengandung kata
                    if nama in kunci:
                        hasil_id = hasil_id + data_pengarang[kunci]

            if len(hasil_id) == 0:
                print("Pengarang tidak ditemukan.")
            else:
                for id_buku in hasil_id:
                    info = data_buku[id_buku]
                    print(f"{id_buku} - {info['judul']} ({info['pengarang']})")

        elif pilih == "0":
            break

        else:
            print("Pilihan tidak valid.")


# ---------- Tree menggunakan Graph Adjacency List ----------
# Tree adalah graph khusus yang tidak memiliki siklus.
# Setiap hubungan parent ke child disimpan sebagai adjacency list.
def buat_tree_buku():
    tree_buku = {
        "Perpustakaan": ["Teknologi", "Novel", "Pengetahuan"],
        "Teknologi": ["B001", "B003", "B005"],
        "Novel": ["B002", "B004"],
        "Pengetahuan": []
    }

    id_ada = []
    for buku in daftar_buku:
        id_ada.append(buku["id"])

    # Buku yang sudah dihapus dari daftar_buku dibuang dari kategori.
    for kategori in tree_buku:
        if kategori != "Perpustakaan":
            id_masih_ada = []
            for id_buku in tree_buku[kategori]:
                if id_buku in id_ada:
                    id_masih_ada.append(id_buku)
            tree_buku[kategori] = id_masih_ada

    # Buku baru yang belum dimasukkan ke kategori akan ditaruh di Pengetahuan.
    id_terpakai = []
    for isi in tree_buku.values():
        id_terpakai.extend(isi)

    for id_buku in id_ada:
        if id_buku not in id_terpakai:
            tree_buku["Pengetahuan"].append(id_buku)

    return tree_buku


def tampilkan_tree(tree_buku, data_buku, nama_node="Perpustakaan", tingkat=0):
    label = nama_node
    if nama_node in data_buku:  # judul buku diambil dari Maps, O(1)
        label = nama_node + " - " + data_buku[nama_node]["judul"]
    print("  " * tingkat + "|-- " + label + f" (level {tingkat})")

    if nama_node in tree_buku:
        for anak in tree_buku[nama_node]:
            tampilkan_tree(tree_buku, data_buku, anak, tingkat + 1)


def hitung_tinggi(tree_buku, nama_node="Perpustakaan"):
    # tinggi = jumlah edge pada jalur terpanjang dari node sampai daun
    if nama_node not in tree_buku or len(tree_buku[nama_node]) == 0:
        return 0
    tertinggi = 0
    for anak in tree_buku[nama_node]:
        tinggi_anak = hitung_tinggi(tree_buku, anak)
        if tinggi_anak > tertinggi:
            tertinggi = tinggi_anak
    return tertinggi + 1


def cari_daun(tree_buku, nama_node, hasil):
    # daun = node yang tidak punya anak
    if nama_node not in tree_buku or len(tree_buku[nama_node]) == 0:
        hasil.append(nama_node)
    else:
        for anak in tree_buku[nama_node]:
            cari_daun(tree_buku, anak, hasil)


# ---------- BFS (penelusuran Graph) ----------
# Tree di atas disimpan sebagai adjacency list (dictionary: node -> daftar anak),
# jadi tree ini sekaligus sebuah graph. BFS menelusurinya per level memakai Queue
# (linked list). Tidak perlu daftar "dikunjungi" karena tree tidak punya siklus.
def bfs(tree_buku, awal):
    # O(V + E)
    urutan = []
    level = {awal: 0}

    antrian = Queue()
    antrian.enqueue(awal)

    while not antrian.kosong():
        sekarang = antrian.dequeue()
        urutan.append((sekarang, level[sekarang]))

        if sekarang in tree_buku:
            for anak in tree_buku[sekarang]:
                level[anak] = level[sekarang] + 1
                antrian.enqueue(anak)

    return urutan


def cari_node(teks, tree_buku):
    # Boleh isi nama kategori atau ID buku. Kosong = Perpustakaan.
    teks = teks.strip()
    if teks == "":
        return "Perpustakaan"
    for induk in tree_buku:
        if induk.lower() == teks.lower():
            return induk
        for anak in tree_buku[induk]:
            if anak == teks.upper():
                return anak
    return None


def menu_tree_graph():
    tree_buku = buat_tree_buku()
    data_buku = buat_maps_buku()

    while True:
        print("\n=== TREE DAN GRAPH BUKU ===")
        print("1. Tampilkan Tree")
        print("2. Tampilkan Graph (Adjacency List)")
        print("3. BFS (telusur per level)")
        print("0. Kembali")
        pilih = input("Pilih menu: ").strip()

        if pilih == "1":
            print("\n=== HIERARKI KATEGORI BUKU ===")
            tampilkan_tree(tree_buku, data_buku)

            daun = []
            cari_daun(tree_buku, "Perpustakaan", daun)
            print("\nRoot        : Perpustakaan")
            print("Tinggi tree :", hitung_tinggi(tree_buku))
            print("Leaf        :", ", ".join(daun))

        elif pilih == "2":
            print("\n=== GRAPH ADJACENCY LIST ===")
            for node, hubungan in tree_buku.items():
                print(f"{node} -> {hubungan}")

        elif pilih == "3":
            awal = cari_node(input("Mulai dari (kategori/ID buku, kosong = Perpustakaan): "), tree_buku)
            if awal is None:
                print("Node tidak ditemukan.")
            else:
                per_level = {}
                for node, level in bfs(tree_buku, awal):
                    if level not in per_level:
                        per_level[level] = []
                    per_level[level].append(node)

                print("\nBFS (per level), level = jumlah langkah dari titik awal:")
                for level in per_level:
                    print(f"  Level {level}: " + ", ".join(per_level[level]))
                if len(per_level) == 1:
                    print("  (node ini tidak punya anak, jadi tidak ada yang ditelusuri lagi)")

        elif pilih == "0":
            break

        else:
            print("Pilihan tidak valid.")


menu_sistem = {
    "1": ("Tampilkan Semua Buku", menu_tampilkan_semua),
    "2": ("Tambah Buku Baru", tambah_buku),
    "3": ("Hapus Buku", hapus_buku),
    "4": ("Ubah Status Peminjaman", ubah_status_pinjam),
    "5": ("Lihat Denah Rak", tampilkan_rak),
    "6": ("Cari Judul Buku", menu_cari_berdasarkan_judul),
    "7": ("Cari ID Buku", menu_cari_berdasarkan_id),
    "8": ("Urutkan Daftar", menu_urutkan_buku),
    "9": ("Statistik Buku", menu_fitur_rekursif),
    "10": ("Antrean Peminjaman (Queue)", menu_antrean),
    "11": ("Data Buku (Maps)", menu_maps),
    "12": ("Kategori Buku (Tree + Graph)", menu_tree_graph),
}

if __name__ == "__main__":
    for b in daftar_buku:
        taruh_di_rak(b["id"])

    while True:
        print("\n=== PERPUSTAKAAN MINI ===")
        for kunci, (nama_menu, _) in menu_sistem.items():
            print(f"{kunci}. {nama_menu}")
        pilihan = input("Pilih menu (0 untuk keluar): ")

        if pilihan == "0":
            print("Terima kasih telah menggunakan sistem!")
            break
        if pilihan in menu_sistem:
            menu_sistem[pilihan][1]()
        else:
            print("Pilihan tidak valid. Silakan coba lagi.")