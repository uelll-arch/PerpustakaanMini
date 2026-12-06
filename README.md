<div align="center">

# 📚 Perpustakaan Mini

**Sistem manajemen perpustakaan berbasis terminal, dibangun dengan Python**
*Penerapan struktur data untuk mata kuliah Struktur Data*

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Mata Kuliah](https://img.shields.io/badge/Mata%20Kuliah-Struktur%20Data-8A2BE2?style=for-the-badge)
![Library](https://img.shields.io/badge/Library%20Tambahan-Tidak%20Ada-2EA44F?style=for-the-badge)

</div>

---

## ✨ Tentang Project

Perpustakaan Mini adalah program berbasis terminal yang mengelola data buku, rak, dan peminjaman. Project ini dikerjakan dalam dua tahap:

- 🧱 **Mini Project**: array, searching, sorting, dan rekursif
- 🚀 **UAS**: linked list, queue, maps, tree, dan graph

Tidak butuh library tambahan, cukup Python 3.

---

## 🧭 Fitur

| No | Menu | Keterangan |
|:--:|------|------------|
| 1 | 📖 Tampilkan Semua Buku | Daftar buku dalam bentuk tabel |
| 2 | ➕ Tambah Buku Baru | ID otomatis (B006, B007, dst.) dan langsung ditaruh di rak |
| 3 | 🗑️ Hapus Buku | Hapus berdasarkan ID, rak ikut dikosongkan |
| 4 | 🔄 Ubah Status Peminjaman | Tersedia ⇄ Dipinjam |
| 5 | 🗄️ Lihat Denah Rak | Denah rak 3 baris x 4 kolom |
| 6 | 🔎 Cari Judul Buku | Linear search berdasarkan kata kunci |
| 7 | 🎯 Cari ID Buku | Binary search (iteratif dan rekursif) |
| 8 | 📊 Urutkan Daftar | Bubble sort atau selection sort |
| 9 | 📈 Statistik Buku | Hitung buku tersedia secara rekursif |
| 10 | 🧾 Antrean Peminjaman | Queue yang dibangun dari linked list |
| 11 | 🗂️ Data Buku | Maps (dictionary) berdasarkan ID dan pengarang |
| 12 | 🌳 Kategori Buku | Tree, Graph, dan BFS |

---

## 🧠 Struktur Data yang Dipakai

### 🧱 Mini Project (menu 1 sampai 9)

| Konsep | Penerapan | Kompleksitas |
|--------|-----------|:------------:|
| Array 1D | `daftar_buku` | - |
| Array 2D | `rak_buku` (3 x 4) | O(baris x kolom) |
| Linear Search | Cari berdasarkan judul | O(n) |
| Binary Search | Cari berdasarkan ID | O(log n) |
| Bubble Sort | Urutkan daftar buku | O(n) sampai O(n²) |
| Selection Sort | Urutkan daftar buku | O(n²) |
| Rekursif | Hitung dan tampilkan buku | O(n) |

### 🚀 UAS (menu 10 sampai 12)

| Konsep | Penerapan | Kompleksitas |
|--------|-----------|:------------:|
| Linked List | `class Node` (data dan next) | - |
| Queue | `class Queue` dengan pointer `front` dan `rear` | O(1) |
| Maps | ID buku dan nama pengarang sebagai key | O(1) rata-rata |
| Tree | Pohon kategori: root, level, tinggi, leaf | - |
| Graph | Tree disimpan sebagai adjacency list | - |
| BFS | Telusur graph per level memakai Queue | O(V + E) |

---

## 🔍 Penjelasan Fitur UAS

### 🧾 Antrean Peminjaman (Queue + Linked List)
Aturan antrean **FIFO**: masuk dari belakang, keluar dari depan.

- Peminjam masuk antrean dengan nama dan ID buku
- Hanya buku berstatus **Tersedia** yang bisa diantre
- Satu buku tidak bisa diantre dua kali
- Saat dilayani (dequeue), status buku berubah menjadi **Dipinjam**

### 🗂️ Data Buku (Maps)
Data disimpan sebagai dictionary, jadi pencarian lewat key tidak perlu menelusuri seluruh daftar. Pencarian pengarang bisa pakai nama lengkap atau sebagian nama.

### 🌳 Kategori Buku (Tree, Graph, BFS)

```
Perpustakaan
├── Teknologi   : B001, B003, B005
├── Novel       : B002, B004
└── Pengetahuan : (buku baru otomatis masuk ke sini)
```

Buku yang dihapus otomatis hilang dari pohon. Menu ini punya tiga pilihan:

1. **Tampilkan Tree**: hierarki lengkap dengan level, root, tinggi, dan leaf
2. **Tampilkan Graph**: adjacency list dari pohon yang sama
3. **BFS**: penelusuran per level dari kategori, ID buku, atau Perpustakaan

Contoh output BFS:

```
BFS (per level), level = jumlah langkah dari titik awal:
  Level 0: Perpustakaan
  Level 1: Teknologi, Novel, Pengetahuan
  Level 2: B001, B003, B005, B002, B004
```

---

## ▶️ Cara Menjalankan

```bash
# 1. cek Python
python --version

# 2. jalankan program (sesuaikan nama file)
python projectUas.py
```

Pilih menu dengan mengetik angkanya. Ketik `0` di menu utama untuk keluar.

---

## 📦 Data Awal

| ID | Judul | Pengarang | Tahun | Status |
|:--:|-------|-----------|:-----:|:------:|
| B001 | Algoritma dan Pemrograman | Rinaldi Munir | 2016 | ✅ Tersedia |
| B002 | Laskar Pelangi | Andrea Hirata | 2005 | ✅ Tersedia |
| B003 | Struktur Data dengan Python | Budi Raharjo | 2019 | ⏳ Dipinjam |
| B004 | Bumi Manusia | Pramoedya Ananta Toer | 1980 | ✅ Tersedia |
| B005 | Basis Data | Abdul Kadir | 2014 | ✅ Tersedia |

> 💡 Data disimpan di memori, jadi kembali ke kondisi awal setiap program dijalankan ulang.

---

## 📝 Catatan

- Kategori B001 sampai B005 ditentukan manual di dalam kode. Buku baru masuk ke **Pengetahuan**.
- Input ID dan nama kategori tidak sensitif huruf besar-kecil, dan spasi di awal atau akhir diabaikan.

---

<div align="center">

Dibuat oleh **Jonathan Immanuel** untuk project UAS mata kuliah Struktur Data

</div>
