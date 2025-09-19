import json
import os
from datetime import datetime

DATA_FILE = "data_penjualan.json"
DATE_FORMAT = "%Y-%m-%d"   # format tanggal: 2025-09-19 misalnya

# ---------- Fungsi bantu ----------
def load_data():
    """Baca file JSON, kembalikan list. Jika file belum ada → list kosong."""
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, 'r') as f:
        return json.load(f)

def save_data(data):
    """Simpan list ke file JSON."""
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

def tampilkan_data():
    """
    Menu 1: Menampilkan semua data.
    Jika ada data lama tanpa field 'tanggal', beri default 'N/A'.
    """
    data = load_data()
    if not data:
        print("\nBelum ada data penjualan.\n")
        return

    print("\n=== Daftar Penjualan Kopi ===")
    print("{:<4} {:<15} {:<8} {:<10} {:<12} {:<10}".format(
        "No","Nama","Jumlah","Harga","Tanggal","Total"))

    for i, d in enumerate(data, 1):
        # --- tangani data lama tanpa field 'tanggal' ---
        tgl = d.get("tanggal", "N/A")
        total = d["jumlah"] * d["harga"]
        print("{:<4} {:<15} {:<8} {:<10} {:<12} {:<10}".format(
            i, d["nama"], d["jumlah"], d["harga"], tgl, total))
    print()

def tambah_data():
    nama = input("Nama Produk : ")
    jumlah = int(input("Jumlah      : "))
    harga = float(input("Harga Satuan: "))
    while True:
        tanggal = input("Tanggal (YYYY-MM-DD): ")
        try:
            datetime.strptime(tanggal, DATE_FORMAT)
            break
        except ValueError:
            print("Format tanggal salah. Gunakan YYYY-MM-DD.")
    data = load_data()
    data.append({"nama": nama, "jumlah": jumlah, "harga": harga, "tanggal": tanggal})
    save_data(data)
    print(">> Data berhasil ditambahkan!\n")

def edit_data():
    data = load_data()
    tampilkan_data()
    if not data: return
    no = int(input("Masukkan nomor data yang mau diedit: "))
    if 1 <= no <= len(data):
        nama = input(f"Nama baru ({data[no-1]['nama']}): ") or data[no-1]['nama']
        jumlah = input(f"Jumlah baru ({data[no-1]['jumlah']}): ") or data[no-1]['jumlah']
        harga  = input(f"Harga baru ({data[no-1]['harga']}): ") or data[no-1]['harga']
        tgl_lama = data[no-1].get('tanggal', 'N/A')
        tanggal = input(f"Tanggal baru ({tgl_lama}): ") or tgl_lama
        # validasi tanggal hanya jika user mengubahnya dan bukan 'N/A'
        if tanggal != tgl_lama or tgl_lama != 'N/A':
            try:
                datetime.strptime(tanggal, DATE_FORMAT)
            except ValueError:
                print("Format tanggal salah. Perubahan tanggal dibatalkan.")
                tanggal = tgl_lama
        data[no-1].update({
            'nama': nama,
            'jumlah': int(jumlah),
            'harga': float(harga),
            'tanggal': tanggal
        })
        save_data(data)
        print(">> Data berhasil diupdate!\n")
    else:
        print("Nomor tidak valid.\n")

def hapus_data():
    data = load_data()
    tampilkan_data()
    if not data: return
    no = int(input("Masukkan nomor data yang mau dihapus: "))
    if 1 <= no <= len(data):
        data.pop(no-1)
        save_data(data)
        print(">> Data berhasil dihapus!\n")
    else:
        print("Nomor tidak valid.\n")

def cari_data():
    keyword = input("Masukkan nama produk yang dicari: ").lower()
    data = load_data()
    hasil = [d for d in data if keyword in d["nama"].lower()]
    if not hasil:
        print(">> Tidak ada produk dengan kata kunci tersebut.\n")
        return
    print("\n=== Hasil Pencarian ===")
    for d in hasil:
        tgl = d.get("tanggal", "N/A")
        total = d["jumlah"] * d["harga"]
        print(f"- {d['nama']} | Jumlah: {d['jumlah']} | Harga: {d['harga']} | "
              f"Tanggal: {tgl} | Total: {total}")
    print()

def total_penjualan():
    data = load_data()
    total = sum(d["jumlah"] * d["harga"] for d in data)
    print(f"\nTotal seluruh penjualan: {total}\n")

def laporan_periode():
    if not load_data():
        print("\nBelum ada data penjualan.\n")
        return
    while True:
        tgl_awal = input("Tanggal awal (YYYY-MM-DD): ")
        try:
            t_awal = datetime.strptime(tgl_awal, DATE_FORMAT)
            break
        except ValueError:
            print("Format tanggal salah.")
    while True:
        tgl_akhir = input("Tanggal akhir (YYYY-MM-DD): ")
        try:
            t_akhir = datetime.strptime(tgl_akhir, DATE_FORMAT)
            break
        except ValueError:
            print("Format tanggal salah.")
    if t_akhir < t_awal:
        print("Tanggal akhir harus >= tanggal awal.")
        return

    data = load_data()
    hasil = []
    for d in data:
        # skip data lama tanpa tanggal
        if "tanggal" not in d: 
            continue
        t_data = datetime.strptime(d['tanggal'], DATE_FORMAT)
        if t_awal <= t_data <= t_akhir:
            hasil.append(d)

    if not hasil:
        print(">> Tidak ada transaksi pada rentang tanggal tersebut.\n")
        return

    print(f"\n=== Laporan Penjualan {tgl_awal} s/d {tgl_akhir} ===")
    grand_total = 0
    for d in hasil:
        total = d['jumlah'] * d['harga']
        grand_total += total
        print(f"- {d['tanggal']} | {d['nama']} | Jumlah: {d['jumlah']} | Harga: {d['harga']} | Total: {total}")
    print(f"Total Penjualan Periode: {grand_total}\n")

# ---------- Menu utama ----------
def main():
    while True:
        print("=== Menu CRUD Penjualan Kopi ===")
        print("1. Tampilkan Data")
        print("2. Tambah Data")
        print("3. Edit Data")
        print("4. Hapus Data")
        print("5. Keluar")
        print("6. Cari Data")
        print("7. Total Semua Penjualan")
        print("8. Laporan Penjualan per Rentang Tanggal")
        pilihan = input("Pilih menu [1-8]: ")

        if pilihan == '1':
            tampilkan_data()
        elif pilihan == '2':
            tambah_data()
        elif pilihan == '3':
            edit_data()
        elif pilihan == '4':
            hapus_data()
        elif pilihan == '5':
            print("Terima kasih!")
            break
        elif pilihan == '6':
            cari_data()
        elif pilihan == '7':
            total_penjualan()
        elif pilihan == '8':
            laporan_periode()
        else:
            print("Pilihan tidak valid.\n")

if __name__ == "__main__":
    main()