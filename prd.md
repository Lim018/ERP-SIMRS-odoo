## PRODUCT REQUIREMENTS DOCUMENT

# SEHATKAN SIMRS

#### Implementasi ERP berbasis Odoo 17 untuk Sistem Informasi Manajemen Rumah Sakit

Versi (^) 1.

##### Tanggal 30 Maret 2026

Status (^) Draft — Internal Review

##### Tim

```
Kelompok 1 — D4 Teknik Informatika
```
##### Informatika

##### Platform Odoo 17 Community Edition

##### Universitas Airlangga · Fakultas Vokasi · 2026


## 1. Ringkasan Eksekutif

##### Dokumen ini mendefinisikan kebutuhan produk untuk implementasi sistem ERP berbasis Odoo

##### 17 Community Edition sebagai tulang punggung platform SEHATKAN SIMRS — Sistem

##### Informasi Manajemen Rumah Sakit yang dirancang untuk menggantikan sistem semi-manual

##### (SIMKES Khanza) yang saat ini digunakan rumah sakit mitra.

##### Odoo dipilih karena modulnya paling relevan dengan kebutuhan operasional rumah sakit:

##### manajemen stok farmasi dengan FIFO/FEFO, auto-billing dari tindakan medis, purchase order

##### digital, serta dashboard KPI real-time — seluruhnya tersedia dalam satu platform terintegrasi

##### tanpa biaya lisensi (Community Edition).

##### Tujuan Utama Batasan Lingkup

- Otomasi pendaftaran pasien &

##### antrian

- Digitalisasi resep & rekam medis

##### (simulasi EMR)

- Manajemen stok obat real-time

##### (FIFO/FEFO)

- Auto-billing pasien & klaim BPJS

##### (simulasi)

- Dashboard KPI manajemen real-

##### time

- Platform: Odoo 17 Community

##### (bukan Enterprise)

- Lingkungan: localhost / server lokal
- Tidak termasuk integrasi live API

##### BPJS/SatuSehat

- Data menggunakan

##### dummy/simulasi

- Tidak termasuk mobile app


## 2. Latar Belakang & Permasalahan

### 2.1 Kondisi Sistem Saat Ini (As-Is)

##### Rumah sakit mitra saat ini mengoperasikan SIMKES Khanza — sistem informasi berbasis Java

##### Swing + MySQL yang dikembangkan secara open source. Meski telah membantu proses

##### digitalisasi awal, sistem ini menunjukkan sejumlah keterbatasan signifikan:

##### # Area Permasalahan

##### 1 Pendaftaran Pasien Input manual, antrian fisik, risiko duplikasi data

##### 2 Rekam Medis

```
Sebagian masih cetak manual, tidak memenuhi standar RME
```
##### Permenkes No.24/

##### 3 Farmasi & Stok Pengecekan stok manual, tidak ada notifikasi low-stock

##### otomatis, risiko over/under stok

##### 4 Billing & Keuangan^

```
Kasir rekap nota fisik secara manual, rentan salah hitung,
```
##### laporan tidak real-time

##### 5 Klaim BPJS^

```
Verifikasi terpisah via portal VClaim (manual bridging), sering
```
##### error dan terlambat

##### 6 Teknologi & Keamanan

```
Arsitektur lama (PHP vanilla/Java Swing), keamanan rentan,
```
##### tidak scalable

### 2.2 Solusi yang Diusulkan

##### Implementasi Odoo 17 sebagai platform ERP terpusat yang mengintegrasikan seluruh proses

##### bisnis rumah sakit dalam satu database, mengeliminasi input data berulang, dan menyediakan

##### laporan manajemen secara real-time.


## 3. Tujuan & Kriteria Keberhasilan

##### Tujuan Bisnis Metrik Keberhasilan (KPI Demo)

##### Eliminasi input data berulang antar bagian 0 input ulang pada alur pendaftaran → farmasi

##### → billing

##### Otomasi manajemen stok farmasi

```
Alert low-stock muncul otomatis ketika stok <
```
##### minimum

##### Auto-billing dari tindakan medis Invoice ter-generate otomatis dalam < 30 detik

##### setelah konfirmasi tindakan

##### Visibilitas data manajemen real-time Dashboard KPI menampilkan data hari ini tanpa

##### proses ekspor manual

##### Pengadaan obat berbasis data historis

```
Purchase Order digital ter-generate dari reorder
```
##### rule otomatis


## 4. User Personas

##### Persona Peran Kebutuhan Utama Pain Point Saat Ini

##### Admin Loket Input pendaftaran, cetak

##### antrian

```
Registrasi cepat tanpa
```
##### duplikasi

```
Input manual lambat,
```
##### antrean menumpuk

##### Dokter / Poli

```
Input diagnosis, resep
```
##### elektronik

```
Akses rekam medis
```
##### cepat, resep digital

```
Rekam medis cetak,
```
##### rawan salah baca

```
Petugas
```
##### Farmasi

```
Dispensing obat,
```
##### manajemen stok

```
Notifikasi resep masuk,
```
##### stok real-time

```
Cek stok manual, sering
```
##### kehabisan

##### Kasir Billing, pembayaran,

##### klaim

```
Invoice otomatis, rekap
```
##### mudah

```
Rekap nota fisik, salah
```
##### hitung

```
Manajemen /
```
##### Direktur

```
Monitoring KPI, laporan
```
##### strategis

```
Dashboard real-time,
```
##### laporan instan

```
Laporan manual, data
```
##### selalu terlambat


## 5. Fitur & Persyaratan Fungsional

##### Prioritas menggunakan skema MoSCoW: P0 = Must Have, P1 = Should Have, P2 = Nice to

##### Have.

### 5.1 Modul Administrasi & Pendaftaran Pasien

##### Modul Odoo: Contacts + CRM + Helpdesk

##### # Kebutuhan Fungsional Prioritas Modul Odoo

###### F-

##### 01

```
Registrasi pasien baru dengan NIK, nama, tanggal
```
##### lahir, dan nomor BPJS

P0 (^) Contacts

###### F-

##### 02

##### Pencarian pasien existing untuk kunjungan ulang P0 Contacts

###### F-

##### 03

##### Pengelolaan antrian digital per poli / unit layanan P0 Helpdesk / CRM

###### F-

##### 04

##### Status verifikasi BPJS (aktif / nonaktif) — simulasi field P1 CRM Custom Field

###### F-

##### 05

##### Cetak kartu kunjungan / label antrian P2 Report / QWeb

### 5.2 Modul Rekam Medis Elektronik (Simulasi EMR)

##### Modul Odoo: Discuss (Chatter) + Custom Notes + CRM Stage

##### # Kebutuhan Fungsional Prioritas Modul Odoo

###### F-

##### 06

```
Input catatan SOAP per kunjungan pasien (chatter /
```
##### note pad)

##### P0 Discuss / Notes

###### F-

##### 07

##### Input diagnosis (teks bebas, simulasi ICD-10) P0 CRM / Custom

###### F-

##### 08 Input tindakan medis yang dilakukan (untuk billing)^

P0 (^) Sale Order Line

###### F-

##### 09 Penerbitan resep elektronik yang terhubung ke farmasi^

P0 (^) Inventory Request

###### F-

##### 10 Riwayat kunjungan pasien dapat dilihat dari satu profil^

P1 (^) Contacts Chatter

### 5.3 Modul Farmasi & Manajemen Stok

##### Modul Odoo: Inventory + Product Catalog

##### # Kebutuhan Fungsional Prioritas Modul Odoo

###### F-

##### 11

##### Katalog produk obat & alat kesehatan dengan kategori P0 Inventory / Product

###### F-

##### 12

##### Stok obat real-time dengan tracking per lokasi gudang P0 Inventory


###### F-

##### 13

```
Strategi FIFO/FEFO untuk pengelolaan expired date
```
##### obat

##### P0 Inventory →

##### Removal Strategy

###### F-

##### 14

```
Aturan reorder otomatis (Reorder Rule) ketika stok <
```
##### minimum

##### P0 Inventory →

##### Reorder Rules

###### F-

##### 15

```
Penerimaan resep dari modul medis → pengurangan
```
##### stok otomatis

P0 (^) Inventory Transfer

###### F-

##### 16 Tracking nomor batch & tanggal expired per item^

##### P1 Inventory →

##### Lot/Serial

### 5.4 Modul Pengadaan Obat

##### Modul Odoo: Purchase

##### # Kebutuhan Fungsional Prioritas Modul Odoo

###### F-

##### 17 Pembuatan Purchase Order digital ke supplier^

P0 (^) Purchase

###### F-

##### 18

##### PO ter-generate otomatis dari Reorder Rules farmasi P

```
Purchase +
```
##### Inventory

###### F-

##### 19

```
Alur persetujuan PO (draft → konfirmasi → terima
```
##### barang)

##### P0 Purchase Approval

###### F-

##### 20

##### Penerimaan barang dan update stok otomatis P

```
Purchase →
```
##### Receipt

###### F-

##### 21

##### Manajemen data supplier / vendor P1 Contacts (Vendor)

### 5.5 Modul Keuangan & Billing

##### Modul Odoo: Invoicing + Accounting

##### # Kebutuhan Fungsional Prioritas Modul Odoo

###### F-

##### 22

```
Invoice pasien ter-generate otomatis dari Sales Order
```
##### tindakan + obat

##### P0 Invoicing

###### F-

##### 23

```
Pencatatan pembayaran pasien (tunai / transfer /
```
##### asuransi)

##### P0 Accounting

###### F-

##### 24

```
Simulasi klaim BPJS (pembuatan invoice ke pihak
```
##### ketiga)

##### P0 Invoicing

###### F-

##### 25

##### Laporan pendapatan harian / mingguan / bulanan P1 Accounting

##### Reports

###### F-

##### 26 Laporan piutang pasien & rekap pembayaran^

P1 (^) Accounting

### 5.6 Modul Dashboard & Pelaporan Manajemen

##### Modul Odoo: Dashboards + Reporting (built-in views)

##### # Kebutuhan Fungsional Prioritas Modul Odoo


###### F-

##### 27

```
Dashboard KPI: jumlah kunjungan, pendapatan, stok
```
##### kritis hari ini

##### P0 Dashboards

###### F-

##### 28

##### Pivot table & grafik tren penjualan / pelayanan P1 Reporting Views

###### F-

##### 29

```
Laporan stok farmasi real-time (qty on hand, qty
```
##### forecast)

P1 (^) Inventory Reports

###### F-

##### 30 Ekspor laporan ke format PDF / Excel^

P2 (^) Native Export


## 6. Persyaratan Non-Fungsional

##### Kategori Persyaratan Target

##### Performa Halaman modul utama (Inventory, Invoicing) harus

##### dapat dimuat

##### < 3 detik

##### Keamanan

```
RBAC — setiap pengguna hanya dapat mengakses
```
##### modul sesuai perannya

##### 5 role berbeda

##### Ketersediaan Sistem harus berjalan stabil selama sesi demo (min.

##### 2 jam)

##### Uptime 100%

##### Kemudahan Pakai Alur utama (daftar pasien → resep → billing) dapat

##### diselesaikan tanpa pelatihan khusus

##### < 10 klik

##### Kompatibilitas Berjalan di browser modern: Chrome / Firefox terbaru Chrome 120+

##### Data

```
Minimal 5 pasien, 10 produk obat, 3 supplier, 5
```
##### transaksi untuk demo

```
Data dummy
```
##### lengkap


## 7. Arsitektur & Technology Stack

##### Komponen Detail

Platform ERP (^) Odoo 17.0 Community Edition (open source, MIT-like license)

##### Backend Language Python 3.10+ (framework Odoo ORM)

Database (^) PostgreSQL 14+ (wajib untuk Odoo, tidak dapat diganti MySQL)

##### Web Server Odoo built-in WSGI server (port 8069) / Nginx reverse proxy (opsional)

##### Frontend Odoo Web Client (Owl.js framework) — tidak perlu custom frontend

##### Sistem Operasi Ubuntu 22.04 LTS (rekomendasi) atau Windows via WSL2 / VirtualBox

##### Spesifikasi Server RAM 4 GB minimum (8 GB direkomendasikan), CPU 2 core, Storage

##### 20 GB

##### Akses http://localhost:8069 (lokal) atau IP server:8069 (jaringan lokal)

### Diagram Integrasi Antar Modul

##### Seluruh modul berkomunikasi melalui satu PostgreSQL database terpusat. Tidak ada API

##### eksternal pada tahap demo — integrasi BPJS dan SatuSehat disimulasikan dengan data dummy.

#### Contacts / CRM →^ Inventory →^ Invoicing

###### →

##### Dashboards

```
Pasien, Dokter,
```
##### Supplier

##### Stok Obat, Resep,

##### PO

(^) Invoice, Pembayaran


## 8. Desain Hak Akses (RBAC)

##### Modul Admin

##### Loket

##### Dokter Farmasi Kasir Manajemen IT

##### Admin

##### Contacts/Pasien R/W R R R R R/W

##### CRM/Antrian R/W R — — R R/W

##### EMR/Catatan — R/W R — R R/W

Inventory (^) — R R/W — R R/W

##### Purchase — — R/W — R R/W

##### Invoicing — — — R/W R R/W

##### Dashboards — — — — R/W R/W

##### Settings/Users — — — — — R/W

##### Keterangan: R = Read Only | R/W = Read & Write | — = Tidak ada akses


## 9. Rencana Implementasi

##### Sprint Durasi Aktivitas Output / Deliverable

(^1) Minggu 1
Instalasi Odoo 17 di Ubuntu/WSL ·
Setup PostgreSQL · Buat database
'sehatkan_simrs' · Aktivasi Developer

##### Mode

```
Odoo berjalan di
```
##### localhost:

##### 2 Minggu 2

```
Konfigurasi modul Contacts + CRM +
Helpdesk · Setup user roles & RBAC ·
```
##### Input data dummy pasien & supplier

```
5 user role aktif, 5 pasien
```
##### dummy terdaftar

##### 3 Minggu 3

```
Konfigurasi modul Inventory · Setup
FIFO/FEFO · Input 10 produk obat ·
Setting Reorder Rules · Konfigurasi
```
##### Purchase

```
Stok real-time aktif, alert
```
##### low-stock berfungsi

(^4) Minggu 4
Konfigurasi Invoicing + Accounting ·
Setup Sales Order → Invoice flow · Uji
coba skenario billing pasien umum &

##### BPJS

```
Invoice auto-generate dari
```
##### tindakan medis

(^5) Minggu 5
Setup Dashboard KPI · Uji alur end-to-
end · Dokumentasi screenshot ·
Finalisasi laporan & persiapan

##### presentasi

```
Demo siap, laporan
```
##### lengkap


## 10. Skenario Demo End-to-End

##### Skenario berikut digunakan untuk memvalidasi keberhasilan implementasi selama presentasi

##### tugas.

### Skenario A — Pelayanan Pasien Baru (± 5 menit)

##### Step Aksi Pelaku Hasil yang Diharapkan

##### 1

```
Daftarkan pasien baru
'Ahmad Rizki' di modul
```
##### Contacts

##### Admin Loket

```
Kontak pasien tersimpan dengan
```
##### kategori 'Pasien'

##### 2

```
Buat tiket antrian di
Helpdesk untuk Poli
```
##### Umum

##### Admin Loket Tiket antrian muncul dengan nomor

##### urut

##### 3

```
Dokter input catatan
SOAP & resep
```
##### 'Amoxicillin 500mg x10'

##### Dokter

```
Catatan tersimpan, resep ter-link ke
```
##### Inventory

##### 4

```
Farmasi konfirmasi
dispensing obat → stok
```
##### berkurang

##### Farmasi

```
Inventory 'Amoxicillin' berkurang 10 unit
```
##### otomatis

##### 5

```
Invoice terbentuk
otomatis → kasir
```
##### konfirmasi pembayaran

##### Kasir Invoice Rp[X] ter-generate, status 'Paid'

##### 6

```
Manajemen cek
dashboard — kunjungan
```
##### & pendapatan hari ini

##### Manajemen

```
Dashboard menampilkan data real-time
```
##### terkini

### Skenario B — Pengadaan Obat Otomatis (± 3 menit)

##### Step Aksi Pelaku Hasil yang Diharapkan

##### 1

```
Tunjukkan stok
'Paracetamol' yang
sudah di bawah
```
##### minimum

##### Farmasi

```
Warning / alert low-stock muncul di
```
##### dashboard

##### 2

```
Jalankan 'Run
Scheduler' → PO ter-
```
##### generate otomatis

##### Farmasi / Sistem

```
Draft Purchase Order ke supplier
```
##### muncul

##### 3

```
Konfirmasi PO →
simulasi terima barang
```
##### (Receive Products)

##### Farmasi

```
Stok Paracetamol bertambah,
```
##### lot/expired tercatat


## 11. Risiko & Mitigasi

##### Risiko Tingkat Mitigasi

```
Instalasi Odoo gagal / error
```
##### dependency

##### Tinggi Gunakan Docker image odoo:17 atau

##### VirtualBox snapshot

```
PostgreSQL tidak terhubung
```
##### ke Odoo

##### Sedang

```
Verifikasi konfigurasi odoo.conf, cek
```
##### pg_hba.conf

```
Performa lambat di laptop <
```
##### 4GB RAM

##### Sedang Matikan modul yang tidak dipakai, gunakan

##### worker=

```
Alur demo tidak berjalan saat
```
##### presentasi

##### Sedang Siapkan video demo recording sebagai backup

```
Data dummy belum lengkap
```
##### sebelum demo

##### Rendah Siapkan data dummy minimal H-2 sebelum

##### presentasi


## 12. Glosarium

##### Istilah Definisi

##### ERP Enterprise Resource Planning —^ sistem integrasi proses bisnis lintas

##### departemen

##### SIMRS Sistem Informasi Manajemen Rumah Sakit

##### EMR Electronic Medical Record — rekam medis elektronik digital

##### FIFO/FEFO First In First Out / First Expired First Out —^ strategi pengeluaran stok

##### berdasarkan urutan masuk atau expired

##### RBAC Role-Based Access Control —^ kontrol akses berdasarkan peran

##### pengguna

##### SOAP

```
Subjective, Objective, Assessment, Plan — format pencatatan rekam
```
##### medis

##### KPI

```
Key Performance Indicator — indikator kinerja utama untuk monitoring
```
##### manajemen

##### PRD

```
Product Requirements Document — dokumen yang mendefinisikan
```
##### kebutuhan produk


