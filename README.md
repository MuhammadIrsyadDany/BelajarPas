# BelajarPas

Landing page dan aplikasi mini **Kuis Gaya Belajar** dalam satu file statis (`index.html`), tanpa instalasi, login, atau database. Data dummy (nama & email) hanya diproses sementara di memori halaman; simulasi tracking (`PageView`, `ViewContent`, `Lead`, `CompleteRegistration`, serta parameter `utm_source`/`utm_medium`/`utm_campaign`) dicatat secara lokal di `window.__trackingLog` dan console tanpa mengirim request jaringan keluar.

## Menjalankan Secara Lokal

Buka `index.html` langsung di browser (Chrome/Edge/Firefox), atau jalankan server statis lokal dari root folder proyek:

```powershell
php -S localhost:8000
```

## Pengujian

- **Uji Logika (`node test-logic.cjs`):** Memverifikasi alur 8 soal, perhitungan skor (Visual, Auditori, Kinestetik, serta kombinasi/tie), gate form nama/email, navigasi kembali, dan reset kuis.
- **Uji E2E Browser (Desktop & Mobile):** Sudah diuji menggunakan headless Chrome pada viewport desktop (`1280×900`) dan mobile (`390×844` tanpa *horizontal overflow*), termasuk validasi form kosong, format email tidak valid, hasil kuis, dan simulasi tracking UTM.
- **Catatan & Aset Uji:** Ringkasan hasil uji tersimpan di `test-results.txt`, dan 4 tangkapan layar terbaru tersedia di folder `screenshots/` (`01-landing.png`, `02-kuis.png`, `03-hasil.png`, `04-mobile-landing.png`).
- **Skrip Tambahan:** `test.py` tersedia sebagai skrip E2E alternatif berbasis Playwright.

## Deployment (Cloudflare Pages)

Proyek ini sudah terhubung dengan repository GitHub dan dideploy ke **Cloudflare Pages**:

- **Repository:** `https://github.com/MuhammadIrsyadDany/BelajarPas` (branch `main`)
- **Pengaturan Build Cloudflare Pages:**
  - Framework preset: `None`
  - Build command: *(kosongkan)*
  - Build output directory: `/`
- **URL Live:** https://belajarpas-7yp.pages.dev

Setiap perubahan yang di-push ke branch `main` akan otomatis memicu deployment ulang di Cloudflare Pages. Pastikan untuk menguji URL live melalui mode **Incognito** di desktop maupun HP.

## Pengumpulan

Unggah dokumen tugas, file proyek/ZIP, serta tangkapan layar ke Google Drive dengan akses **Siapa saja yang memiliki link (Viewer)**, verifikasi tautan lewat mode Incognito, lalu cantumkan tautan demo live (`https://belajarpas-7yp.pages.dev`) dan Google Drive pada dokumen Word. Jangan hapus file hingga proses seleksi selesai.
