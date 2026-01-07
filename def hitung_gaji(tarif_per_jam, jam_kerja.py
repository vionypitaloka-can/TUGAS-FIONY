def hitung_gaji(tarif_per_jam, jam_kerja_per_hari, hari_kerja):
    total_gaji = 0

    for i in range(hari_kerja):
        if jam_kerja_per_hari <= 8:
            total_gaji += jam_kerja_per_hari * tarif_per_jam
        else:
            lembur = jam_kerja_per_hari - 8
            total_gaji += (8 * tarif_per_jam) + (lembur * tarif_per_jam * 1.5)

    return total_gaji


tarif = int(input("Masukkan tarif gaji per jam: "))
jam = int(input("Masukkan jam kerja per hari: "))
hari = int(input("Masukkan jumlah hari kerja: "))

total = hitung_gaji(tarif, jam, hari)
print("Total gaji bulanan: Rp", total)