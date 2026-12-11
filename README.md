# BelajarPas
Buka index.html di browser Chrome/Edge/Firefox (tanpa instalasi, internet, login atau database). Landing page dan kuis dalam satu file. Data dummy hanya berada di memori halaman; tidak ada Pixel aktif atau request jaringan.

## Pengujian
Jalankan node test-logic.cjs untuk simulasi DOM dan logika skor. test.py adalah skrip E2E Playwright untuk Chromium (perlu Python, Playwright dan browser Chromium yang berfungsi; sesuaikan executable_path jika perlu). Jalankan python test.py; skrip menghasilkan tiga tangkapan layar landing, kuis dan hasil. Chromium lokal tidak tersedia; preview Chrome cloud berhasil menguji jalur Visual dan validasi form. Tiga screenshot asli ada di screenshots/. test-results.txt mencatat hasil uji logika dan browser; viewport HP belum diuji langsung.

## Deploy
Unggah hanya index.html ke hosting statis (misalnya GitHub Pages/Netlify). Untuk GitHub Pages, buat repository, unggah index.html, aktifkan Pages dari branch utama dan root; buka URL yang diberikan setelah deployment berhasil. Uji CTA, 8 soal, form kosong/email salah, semua kategori, tie dan HP; buka URL melalui incognito. Jika VPS: konfigurasi Nginx, salin index.html ke document root, atur DNS dan HTTPS, cek firewall 80/443 serta uji akses. Jangan unggah informasi sensitif.
## Pengumpulan
Unggah ZIP dan screenshot yang dihasilkan ke Google Drive, atur siapa saja yang punya link sebagai Viewer, cek incognito, masukkan tautan di dokumen Word. Jangan hapus sampai seleksi selesai.
