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
    judul, pengarang, tahun = input("Judul: "), input("Pengarang: "), input("Tahun: ")
    if not tahun.isdigit():
        return print("Tahun harus angka.")

    counter_id += 1
    id_baru = f"B{counter_id:03d}"
    daftar_buku.append({"id": id_baru, "judul": judul, "pengarang": pengarang,
                        "tahun": int(tahun), "tersedia": True})
    taruh_di_rak(id_baru)
    print("Buku ditambahkan.")


def hapus_buku():
    id_cari = input("ID buku: ").upper()
    for i, buku in enumerate(daftar_buku):  # O(n)
        if buku["id"] == id_cari:
            daftar_buku.pop(i)
            for baris in rak_buku:
                if id_cari in baris:
                    baris[baris.index(id_cari)] = None
            return print("Buku dihapus.")
    print("ID tidak ditemukan.")


def ubah_status_pinjam():
    id_cari = input("ID buku: ").upper()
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
    id_cari = input("ID buku: ").upper()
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
}


# ===================== TAMBAHAN UAS =====================

# ---------- Maps (Dictionary) ----------
def buat_indeks():
    # key = ID buku / nama pengarang, value = datanya
    indeks_id = {}
    indeks_pengarang = {}
    for buku in daftar_buku:
        indeks_id[buku["id"]] = buku

        nama = buku["pengarang"].lower()
        if nama not in indeks_pengarang:
            indeks_pengarang[nama] = []
        indeks_pengarang[nama].append(buku)
    return indeks_id, indeks_pengarang


def menu_cari_id_dict():
    indeks_id, indeks_pengarang = buat_indeks()
    id_cari = input("ID buku: ").upper()

    # cari lewat key, rata-rata O(1)
    if id_cari in indeks_id:
        tampilkan_tabel([indeks_id[id_cari]])
    else:
        print("ID tidak ditemukan.")
    print("Langkah pencarian: 1 (O(1) rata-rata)")


def menu_cari_pengarang_dict():
    indeks_id, indeks_pengarang = buat_indeks()
    nama = input("Nama pengarang: ").lower().strip()

    # kalau namanya persis sama, cari lewat key (O(1))
    if nama in indeks_pengarang:
        tampilkan_tabel(indeks_pengarang[nama])
        return

    # kalau tidak persis, cari key yang mengandung kata tersebut
    hasil = []
    for kunci in indeks_pengarang:
        if nama != "" and nama in kunci:
            hasil = hasil + indeks_pengarang[kunci]

    if len(hasil) > 0:
        tampilkan_tabel(hasil)
    else:
        print("Pengarang tidak ditemukan.")
        print("Pengarang yang ada:")
        for kunci in indeks_pengarang:
            print("-", indeks_pengarang[kunci][0]["pengarang"])


# ---------- Tree (pohon kategori buku) ----------
class Node:
    def __init__(self, nama):
        self.nama = nama
        self.anak = []

    def tambah_anak(self, node_anak):
        self.anak.append(node_anak)


def cetak_tree(node, level=0):
    print("    " * level + "- " + node.nama + " (level " + str(level) + ")")
    for a in node.anak:
        cetak_tree(a, level + 1)


def hitung_tinggi(node):
    if len(node.anak) == 0:  # base case: daun
        return 0
    tertinggi = 0
    for a in node.anak:
        tinggi_anak = hitung_tinggi(a)
        if tinggi_anak > tertinggi:
            tertinggi = tinggi_anak
    return tertinggi + 1


def hitung_node(node):
    total = 1
    for a in node.anak:
        total += hitung_node(a)
    return total


def cari_daun(node, hasil):
    if len(node.anak) == 0:
        hasil.append(node.nama)
    for a in node.anak:
        cari_daun(a, hasil)


# bikin pohonnya
root = Node("Perpustakaan")
teknologi = Node("Teknologi")
pemrograman = Node("Pemrograman")
python_node = Node("Python")
basis_data = Node("Basis Data")
sastra = Node("Sastra")
novel = Node("Novel Indonesia")

root.tambah_anak(teknologi)
root.tambah_anak(sastra)
teknologi.tambah_anak(pemrograman)
teknologi.tambah_anak(basis_data)
pemrograman.tambah_anak(python_node)
sastra.tambah_anak(novel)

# kategori tiap buku (ID buku -> kategori di tree)
kategori_buku = {
    "B001": "Pemrograman",
    "B002": "Novel Indonesia",
    "B003": "Python",
    "B004": "Novel Indonesia",
    "B005": "Basis Data",
}


def menu_tree():
    print("\n--- Pohon Kategori Buku ---")
    cetak_tree(root)

    daun = []
    cari_daun(root, daun)
    print("\nRoot        :", root.nama)
    print("Jumlah node :", hitung_node(root))
    print("Tinggi tree :", hitung_tinggi(root))
    print("Leaf        :", ", ".join(daun))

    print("\nBuku per kategori:")
    for buku in daftar_buku:
        if buku["id"] in kategori_buku:
            kategori = kategori_buku[buku["id"]]
        else:
            kategori = "(belum dikategorikan)"
        print(f"{buku['id']}  {buku['judul']:<30}-> {kategori}")


# ---------- Graph (adjacency list pakai dictionary) ----------
# bentuknya {node: {tetangga: bobot}}
def tree_ke_graph(node, graph):
    # ubah tree jadi graph, tiap parent-child jadi edge dua arah (bobot 3)
    if node.nama not in graph:
        graph[node.nama] = {}
    for a in node.anak:
        if a.nama not in graph:
            graph[a.nama] = {}
        graph[node.nama][a.nama] = 3
        graph[a.nama][node.nama] = 3
        tree_ke_graph(a, graph)


graph_pohon = {}  # graph hasil konversi tree aja
tree_ke_graph(root, graph_pohon)

graph_bobot = {}  # graph yang sama + jalan pintas
tree_ke_graph(root, graph_bobot)
graph_bobot["Pemrograman"]["Basis Data"] = 1
graph_bobot["Basis Data"]["Pemrograman"] = 1
graph_bobot["Teknologi"]["Sastra"] = 2
graph_bobot["Sastra"]["Teknologi"] = 2


def cari_nama_node(teks, graph):
    # bisa input nama kategori atau ID buku, kosong = Perpustakaan
    teks = teks.strip()
    if teks == "":
        return "Perpustakaan"
    if teks.upper() in kategori_buku:
        return kategori_buku[teks.upper()]
    for nama in graph:
        if nama.lower() == teks.lower():
            return nama
    return None


def menu_lihat_graph():
    print("\n--- Graph (Adjacency List) ---")
    for nama in graph_bobot:
        daftar = []
        for tetangga in graph_bobot[nama]:
            daftar.append(f"{tetangga}({graph_bobot[nama][tetangga]})")
        print(f"{nama:<16}: " + ", ".join(daftar))
    print("\nJalan pintas: Pemrograman-Basis Data (1), Teknologi-Sastra (2)")
    print("Edge dari tree bobotnya 3")


# ---------- BFS & DFS ----------
def bfs(graph, awal):
    # pakai queue (list, ambil dari depan). O(V + E)
    dikunjungi = [awal]
    antrian = [awal]
    level = {awal: 0}

    while len(antrian) > 0:
        sekarang = antrian.pop(0)  # dequeue
        print("  level", level[sekarang], ":", sekarang)
        for tetangga in graph[sekarang]:
            if tetangga not in dikunjungi:
                dikunjungi.append(tetangga)
                antrian.append(tetangga)  # enqueue
                level[tetangga] = level[sekarang] + 1


def dfs(graph, sekarang, dikunjungi, kedalaman):
    # rekursif. O(V + E)
    dikunjungi.append(sekarang)
    print("  " + "    " * kedalaman + sekarang)
    for tetangga in graph[sekarang]:
        if tetangga not in dikunjungi:
            dfs(graph, tetangga, dikunjungi, kedalaman + 1)


def menu_bfs_dfs():
    awal = cari_nama_node(input("Mulai dari (kategori/ID buku, kosong = Perpustakaan): "), graph_pohon)
    if awal is None:
        print("Node tidak ditemukan.")
        return

    print("\nBFS (per level):")
    bfs(graph_pohon, awal)

    print("\nDFS (sedalam mungkin dulu):")
    dfs(graph_pohon, awal, [], 0)


# ---------- Dijkstra ----------
def dijkstra(graph, awal):
    # O(V^2) karena cari node terkecil pakai loop biasa
    jarak = {}
    sebelum = {}
    belum_dicek = []
    for nama in graph:
        jarak[nama] = 999999
        sebelum[nama] = None
        belum_dicek.append(nama)
    jarak[awal] = 0

    while len(belum_dicek) > 0:
        # ambil node yang jaraknya paling kecil
        terkecil = belum_dicek[0]
        for nama in belum_dicek:
            if jarak[nama] < jarak[terkecil]:
                terkecil = nama
        belum_dicek.remove(terkecil)

        # cek tetangganya, update kalau ada jalur lebih pendek
        for tetangga in graph[terkecil]:
            jarak_baru = jarak[terkecil] + graph[terkecil][tetangga]
            if jarak_baru < jarak[tetangga]:
                jarak[tetangga] = jarak_baru
                sebelum[tetangga] = terkecil
    return jarak, sebelum


def menu_dijkstra():
    print("Node:", ", ".join(graph_bobot))
    awal = cari_nama_node(input("Dari (kosong = Perpustakaan): "), graph_bobot)
    tujuan = cari_nama_node(input("Ke (kategori/ID buku): "), graph_bobot)
    if awal is None or tujuan is None:
        print("Node tidak ditemukan.")
        return

    jarak, sebelum = dijkstra(graph_bobot, awal)
    jarak_pohon, sebelum_pohon = dijkstra(graph_pohon, awal)

    # susun jalur dari belakang
    jalur = []
    sekarang = tujuan
    while sekarang is not None:
        jalur.insert(0, sekarang)
        sekarang = sebelum[sekarang]

    print("Rute  :", " -> ".join(jalur))
    print(f"Jarak : {jarak[tujuan]} (tanpa jalan pintas: {jarak_pohon[tujuan]})")


menu_sistem["10"] = ("Cari ID Buku (Dictionary)", menu_cari_id_dict)
menu_sistem["11"] = ("Cari Pengarang (Dictionary)", menu_cari_pengarang_dict)
menu_sistem["12"] = ("Pohon Kategori (Tree)", menu_tree)
menu_sistem["13"] = ("Lihat Graph", menu_lihat_graph)
menu_sistem["14"] = ("Telusuri Graph (BFS & DFS)", menu_bfs_dfs)
menu_sistem["15"] = ("Rute Terpendek (Dijkstra)", menu_dijkstra)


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