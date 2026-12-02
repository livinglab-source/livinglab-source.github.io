# Jurnal Rumah Kaca

Satu repositori Hugo Extended untuk GitHub Pages. Halaman pengelola menggunakan [Pages CMS](https://app.pagescms.org/) dengan formulir di `.pages.yml`. Halaman publik tidak memuat JavaScript, token, atau font dari layanan luar.

## Melihat secara lokal

Gunakan [Hugo Extended 0.152.2](https://github.com/gohugoio/hugo/releases/tag/v0.152.2) atau versi kompatibel, lalu jalankan `hugo server --disableLiveReload` dan buka alamat yang ditampilkan. Untuk memeriksa draf secara lokal, tambahkan `--buildDrafts`. Build produksi: `hugo --minify --baseURL https://NAMA.github.io/REPO/`.

## Menghubungkan GitHub dan CMS

1. Kirim sumber proyek ini ke branch `main` di repositori GitHub Anda. Jangan sertakan `public/`, `resources/_gen/`, atau `.taste-skill/`.
2. Di **Settings → Pages → Build and deployment → Source**, pilih **GitHub Actions**. Buka **Actions → Terbitkan jurnal → Run workflow** pada `main` untuk penerbitan pertama. Workflow mendeteksi sendiri alamat `nama.github.io` maupun `nama.github.io/repo/`.
3. Masuk ke **[Pages CMS](https://app.pagescms.org/)** dengan GitHub. Pasang GitHub App untuk **Only select repositories**, pilih repositori ini, lalu buka branch `main`. Untuk penulis lain, gunakan undangan **Collaborators** di CMS. Aktifkan 2FA pada akun pengelola.

## Menulis dan mengganti identitas

- Pilih **Kabar Terbaru → New entry**. Isi judul, ringkasan, penulis, tanggal, topik, dan isi. Masukkan gambar melalui pustaka media CMS. Isi deskripsi foto sampul agar foto dapat dipahami pembaca layar. Pertahankan **Simpan sebagai draf** sampai siap tayang.
- Untuk terbit, gunakan tanggal hari ini atau sebelumnya, matikan status draf lalu simpan. Tunggu **Terbitkan jurnal** berwarna hijau di Actions. Tanggal masa depan perlu build baru setelah tanggal terbit. Menyalakan draf kembali akan menarik kabar dari situs setelah build berhasil.
- Pilih **Proyek → New entry** untuk menambahkan nama, ringkasan, dan tautan HTTPS ke laman proyek. Matikan status draf agar tautan muncul di `/proyek/`. Beranda menampilkan hingga tiga proyek terbit menurut abjad; bagian ini tersembunyi saat kosong.
- Pilih **Tentang Kami** untuk menyunting judul, pengantar, isi, dan foto opsional di `/tentang-kami/`. Akses editor langsung di Pages CMS; halaman publik hanya menyediakan navigasi pembaca.
- Pilih **Identitas situs** untuk mengganti nama, judul, pengantar, logo, dan foto utama. Jika logo atau foto dikosongkan, situs memakai tanda rumah kaca bawaan. Foto utama lanskap dianjurkan; bagian tengah foto tetap terlihat ketika dipotong di HP.
- Unggah foto pengganti ke pustaka media CMS dengan nama berkas baru, lalu pilih pada **Identitas situs**, **Kabar Terbaru**, atau **Tentang Kami** sesuai letaknya. Foto kecil di kolase dan daftar mengikuti sampul kabar secara otomatis. Gunakan JPG, PNG, atau WebP diam, maksimal 2 MiB dan 24 megapiksel.
- Gunakan **Metadata foto** bila ingin mencatat fotografer, sumber, atau lisensi. Informasi ini mengikuti gambar yang dipilih, tanpa daftar kredit di footer. Jika menimpa gambar dengan nama berkas yang sama, perbarui atau hapus entri metadata lamanya.
- **Empat kabar awal adalah contoh editorial**, bukan laporan penelitian Living Lab. Ubah atau tarik menjadi draf sebelum peluncuran bila tidak akan dipakai. Font lokal menyertakan lisensi di `static/fonts/`.

## Struktur dan batas akses

| Lokasi | Isi |
|---|---|
| `content/artikel/` | Sumber kabar Markdown; alamat lama dipertahankan |
| `data/proyek/` | Satu berkas YAML per tautan proyek |
| `content/tentang-kami/_index.md` | Profil yang disunting lewat CMS |
| `assets/media/` | Unggahan sumber; Hugo menerbitkan ukuran yang dirujuk halaman |
| `data/identitas.yaml` | Identitas situs dari CMS |
| `.pages.yml` | Formulir dan pustaka media Pages CMS |
| `layouts/`, `assets/css/` | Template dan tampilan |
| `.github/workflows/pages.yml` | Validasi, build, dan publikasi hasil `public/` |

Draf dan media sumber tetap dapat dilihat di **repositori publik**. Status draf bukan pengaturan kerahasiaan. Gunakan hanya konten yang layak disimpan di repositori tersebut. Jika build gagal, versi publik terakhir tetap tersedia; lihat nama berkas yang dilaporkan di Actions. Untuk menjalankan validasi lokal, gunakan Python 3.12+ dalam lingkungan virtual: `python -m pip install -r scripts/requirements.txt`, lalu `python scripts/validate.py`.
