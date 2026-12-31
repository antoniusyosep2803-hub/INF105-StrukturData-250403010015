# Praktikum 13: Hash Table

- **Nama:** Antonius Yosep
- **NIM:** 250403010015
- **Kelas:** [B]

## Cara Menjalankan

```
python praktikum_13.py
python -m unittest test_praktikum_13.py
```

## Screenshot

[![alt text](image.png)`]

[![alt text](image-1.png)t`]

## Trace Kolisi (kapasitas 7)

| Kunci | Hash (k % 7) | Slot Linear Probing | Jumlah probe |
|------:|-------------:|--------------------:|-------------:|
| 10 | 3 | 3 | 1 |
| 24 | 3 | 4 | 2 |
| 17 | 3 | 5 | 3 |
| 18 | 4 | 6 | 3 |
| 31 | 3 | 0 | 5 |

- Separate Chaining: bucket 3 = 31 → 17 → 24 → 10, bucket 4 = 18.
- Linear Probing: `[31, None, None, 10, 24, 17, 18]`
- Rehashing: kapasitas 7 → 14 pada penyisipan ke-5 (5/7 = 0,714 > 0,7),
  lalu 14 → 28 pada penyisipan ke-10 (10/14 = 0,714 > 0,7).

## Analisis 1: Mengapa menyisipkan di head, bukan di tail?

Menyambung simpul di head hanya mengubah dua referensi, sehingga waktunya
O(1) berapa pun panjang rantai. Menyisipkan di tail tanpa pointer tail
mengharuskan penelusuran sampai ujung, yaitu O(k) untuk rantai sepanjang k.

Catatan: `put` tetap menelusuri rantai untuk memeriksa key duplikat, sehingga
total operasi `put` tetap O(k). Keuntungan head ada pada langkah penyisipannya:
tidak perlu menyimpan pointer tail atau memperlakukan bucket kosong secara
khusus.

## Analisis 2: Mengapa delete() memakai Tombstone?

Pada Linear Probing, pencarian berhenti saat menemukan slot `None` karena itu
dianggap akhir rantai probing. Jika slot 24 (indeks 4) diisi `None`, `get(17)`
mulai di indeks 3, lalu menemukan `None` di indeks 4 dan menyimpulkan 17 tidak
ada, padahal 17 tersimpan di indeks 5. Sentinel `_DELETED` menandai bahwa slot
boleh dipakai lagi oleh `put`, tetapi pencarian harus tetap berlanjut.

## Analisis 3: Primary vs Secondary Clustering dan Double Hashing

**Primary clustering** terjadi pada Linear Probing. Slot terisi yang berdekatan
membentuk blok panjang. Kunci apa pun yang hash-nya jatuh di dalam blok harus
berjalan sampai ujung blok dan membuatnya makin panjang, sehingga kinerja
turun cepat saat load factor tinggi.

**Secondary clustering** terjadi misalnya pada Quadratic Probing. Kunci dengan
hash awal sama mengikuti urutan probe yang persis sama. Dampaknya lebih ringan
daripada primary clustering karena kunci dengan hash awal berbeda tidak
menyatu dalam satu blok yang berurutan.

**Double Hashing** memakai `indeks = (h1(k) + i * h2(k)) mod m`. Jarak lompatan
bergantung pada kunci, sehingga blok berurutan tidak mudah terbentuk (mengurangi
primary clustering) dan kunci dengan h1 sama umumnya mendapat urutan probe
berbeda karena h2 berbeda (mengurangi secondary clustering). Syaratnya,
h2(k) tidak boleh 0 dan harus relatif prima terhadap m agar semua slot dapat
dikunjungi.