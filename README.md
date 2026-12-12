# Turtle Art

Seni generatif satu file: 300 garis berputar dengan warna berganti dan ketebalan yang naik perlahan, sampai membentuk pola spiral abstrak. Seluruh gambar digambar ulang tiap kali dijalankan, jadi tiap run bisa terlihat beda.

## Cara kerja

- Kanvas hitam 800×800
- Palet 6 warna neon
- Tiap iterasi: maju `i × 1.2` langkah lalu belok 59°, sehingga pola berulang membentuk bintang spiral
- Ketebalan garis naik dari 1 px mengikuti indeks iterasi

## Menjalankan

```bash
python turtle_art.py
```

Jendela akan menutup saat diklik (`exitonclick`).

## Stack

- Python 3
- `turtle` (bawaan Python)
