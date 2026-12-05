# Nama : Nadia Azzahra Daulay | NIM : 4332611021 | Kelas : RKS Malam A

import hashlib

PORT_BAHAYA = [21, 23, 3389]


# Soal 3
def muat(nama):
    ports = []
    try:
        with open(nama) as f:
            for baris in f:
                if baris.strip():
                    ports.append(int(baris))
    except FileNotFoundError:
        print(nama, "tidak ada, mulai dengan data kosong.")
    except ValueError:
        print(nama, "berisi data bukan angka, mulai dengan data kosong.")
        ports = []
    return ports


def menu_cek_port(ports):
    if not ports:
        print("Belum ada port untuk dicek.")
        return
    for p in ports:
        if p in PORT_BAHAYA:
            print(p, "berisiko")
        else:
            print(p, "aman")

def menu_hash_teks():
    teks = input("Teks: ")
    print(hashlib.sha256(teks.encode()).hexdigest())


# Soal 1
def hash_berkas(nama):
    with open(nama, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


# Soal 1
def menu_cek_integritas():
    nama = input("Nama berkas: ").strip()
    try:
        hash_sekarang = hash_berkas(nama)
    except OSError:
        print("Berkas", nama, "tidak bisa dibuka.")
        return

    nama_baseline = "baseline-" + nama
    try:
        with open(nama_baseline) as f:
            hash_lama = f.read().strip()
    except FileNotFoundError:
        with open(nama_baseline, "w") as f:
            f.write(hash_sekarang)
        print("Baseline disimpan ke", nama_baseline)
        return

    if hash_sekarang == hash_lama:
        print("AMAN:", nama, "tidak berubah.")
    else:
        print("PERINGATAN:", nama, "sudah berubah!")


def main():
    # Soal 3
    ports = muat("ports.txt")

    while True:
        print("== TOOLKIT RKS ==")
        print("1. Cek port")
        print("2. Hash teks")
        print("3. Cek integritas berkas")
        print("0. Keluar")
        pilih = input("Pilih [1/2/3/0]: ").strip()

        if pilih == "1":
            menu_cek_port(ports)
        elif pilih == "2":
            menu_hash_teks()
        # Soal 1
        elif pilih == "3":
            menu_cek_integritas()
        elif pilih == "0":
            print("Sampai jumpa")
            break
        else:
            print("Pilihan", pilih, "tidak dikenal.")


if __name__ == "__main__":
    main()
                  