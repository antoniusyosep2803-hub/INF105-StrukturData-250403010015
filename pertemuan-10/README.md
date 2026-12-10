# Praktikum 10 — Binary Search Tree (BST) dan Simulasi Rotasi AVL

## Identitas Mahasiswa
- Nama: Antonius Yosep
- NIM: 250403010015
- Kelas: **Isi sesuai kelas Anda**

## Daftar Berkas
- `praktikum_10.py` — implementasi BST, penghapusan, tinggi pohon, Balance Factor, dan rotasi AVL.
- `test_praktikum_10.py` — pengujian otomatis menggunakan `unittest`.

## Cara Menjalankan
Buka terminal pada folder `pertemuan-10`, lalu jalankan:

```bash
python praktikum_10.py
python -m unittest test_praktikum_10.py
```

## Ringkasan Hasil Program
Hasil utama yang diharapkan:
- Inorder awal: `[20, 30, 40, 50, 60, 70, 80]`
- Pencarian 40: `True`
- Pencarian 99: `False`
- Setelah menghapus 20: `[30, 40, 50, 60, 70, 80]`
- Setelah menghapus 30: `[40, 50, 60, 70, 80]`
- Setelah menghapus 50: `[40, 60, 70, 80]`
- Root baru setelah menghapus 50: `60`
- Pohon balanced tujuh simpul: tinggi `2`, Balance Factor root `0`.
- Pohon skewed tujuh simpul: tinggi `6`, Balance Factor root `-6`.
- Contoh rantai 10–20–30 setelah left rotation memiliki root `20` dan tinggi turun dari `2` menjadi `1`.

## Diagram Struktur BST Awal

```text
          50
        /    \
      30      70
     /  \    /  \
   20   40  60   80
```

## Jawaban Analisis 1
**Mengapa inorder traversal BST selalu menghasilkan urutan ascending?**

Karena aturan BST menempatkan nilai yang lebih kecil dari suatu simpul di subtree kiri dan nilai yang lebih besar di subtree kanan. Inorder traversal mengunjungi subtree kiri terlebih dahulu, kemudian simpul saat ini, lalu subtree kanan (Left–Node–Right). Dengan aturan penempatan tersebut, semua nilai yang dikunjungi dari kiri lebih kecil, sedangkan nilai di kanan lebih besar. Karena itu hasilnya selalu terurut dari kecil ke besar, tidak bergantung pada urutan penyisipan data.

## Jawaban Analisis 2
**Di mana letak In-Order Predecessor dan mengapa penggantian tetap valid?**

In-Order Predecessor adalah nilai terbesar pada subtree kiri dari simpul yang akan dihapus. Nilai ini lebih besar daripada seluruh nilai lain di subtree kiri, tetapi tetap lebih kecil daripada nilai pada subtree kanan. Karena itu predecessor dapat menggantikan simpul yang memiliki dua anak tanpa melanggar aturan BST. Alternatifnya, In-Order Successor adalah nilai terkecil pada subtree kanan.

## Jawaban Analisis 3
**Mengapa std::map dan TreeMap umumnya menggunakan Red-Black Tree, bukan AVL Tree?**

Red-Black Tree menjaga tinggi pohon tetap seimbang dengan aturan warna dan rotasi, tetapi umumnya melakukan penyeimbangan yang lebih longgar dibandingkan AVL. Akibatnya, operasi penyisipan dan penghapusan sering membutuhkan lebih sedikit penyesuaian. Untuk struktur key-value umum yang melakukan banyak perubahan data, kompromi ini membuat Red-Black Tree efisien secara keseluruhan. AVL memiliki keseimbangan lebih ketat sehingga pencarian dapat sedikit lebih cepat, tetapi biaya pemeliharaan keseimbangannya dapat lebih besar. Keduanya menjaga operasi utama tetap berorde logaritmik.

## Catatan Screenshot
Tambahkan screenshot asli dari terminal setelah menjalankan:
1. `python praktikum_10.py`
2. `python -m unittest test_praktikum_10.py`

Screenshot belum disertakan otomatis; ambil dari komputer Anda menggunakan `Windows + Shift + S`, lalu simpan di folder ini atau masukkan ke README sebelum dikumpulkan.

## Pengumpulan ke GitHub
Dari folder utama repositori, jalankan:

```bash
git status
git add pertemuan-10/
git commit -m "docs & feat(pertemuan-10): complete custom BST CRUD, AVL rotations, and unit tests"
git push origin main
```

Setelah berhasil, buka repositori GitHub dan salin URL folder `pertemuan-10` untuk dikumpulkan di SPADA.
