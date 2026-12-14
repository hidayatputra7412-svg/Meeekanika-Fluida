
# ============================================
# SIMULASI PENGARUH DIAMETER PIPA
# TERHADAP KECEPATAN ALIRAN AIR
# Berdasarkan Persamaan Kontinuitas
# ============================================

# 1. Memanggil library
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# 2. Menentukan parameter simulasi
Q = 0.001  # Debit air (m3/s)

# Variasi diameter pipa (mm)
diameter_mm = np.array([25, 40, 50, 65, 80, 100])

# 3. Konversi diameter dari mm ke meter
diameter_m = diameter_mm / 1000

# 4. Menghitung luas penampang pipa
luas = (np.pi * diameter_m**2) / 4

# 5. Menghitung kecepatan rata-rata aliran
kecepatan = Q / luas

# 6. Memeriksa debit hasil perhitungan
debit_hasil = luas * kecepatan

# 7. Membuat tabel hasil simulasi
data = pd.DataFrame({
    "Diameter (mm)": diameter_mm,
    "Diameter (m)": diameter_m,
    "Luas Penampang (m2)": luas,
    "Kecepatan (m/s)": kecepatan,
    "Debit Hasil (m3/s)": debit_hasil
})

# 8. Menampilkan hasil simulasi
print("\nSIMULASI PENGARUH DIAMETER PIPA")
print("Debit tetap:", Q, "m3/s")
print("=" * 75)
print(data.to_string(index=False, float_format=lambda x: f"{x:.6f}"))
print("=" * 75)

# 9. Menentukan folder penyimpanan
folder = Path(__file__).resolve().parent

# 10. Menyimpan tabel ke CSV
data.to_csv(
    folder / "hasil_simulasi_diameter_pipa.csv",
    index=False
)

# 11. Membuat grafik diameter terhadap kecepatan
plt.figure(figsize=(8, 5))

plt.plot(
    diameter_mm,
    kecepatan,
    marker="o",
    linewidth=2
)

plt.title("Pengaruh Diameter Pipa terhadap Kecepatan Aliran")
plt.xlabel("Diameter Pipa (mm)")
plt.ylabel("Kecepatan Rata-rata (m/s)")
plt.grid(True)
plt.tight_layout()

# 12. Menyimpan grafik
plt.savefig(
    folder / "grafik_diameter_kecepatan.png",
    dpi=300
)

# 13. Menampilkan grafik
plt.show()

print("\nSimulasi selesai.")
print("Tabel dan grafik berhasil disimpan.")
