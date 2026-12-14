"""
SIMULASI 2D PENGARUH DIAMETER PIPA TERHADAP KECEPATAN ALIRAN AIR
Model ideal berdasarkan persamaan kontinuitas, dengan debit tetap.

Cara menjalankan:
    python -m pip install numpy pandas matplotlib
    python simulasi_2d_diameter_pipa.py

Catatan model:
- Setiap baris menggambarkan satu skenario pipa dengan diameter berbeda.
- Kecepatan gerak partikel dibuat sebanding dengan hasil v = Q/A.
- Gambar 2D bersifat ilustratif, bukan CFD atau simulasi profil kecepatan.
- Tinggi saluran pada gambar hanya untuk membedakan diameter secara visual;
  luas penampang dalam perhitungan tetap dihitung sebagai lingkaran, A = pi D^2/4.
"""

from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Rectangle, FancyArrowPatch


# ============================================================
# 1. PARAMETER SIMULASI
# ============================================================
Q = 0.001  # debit tetap dalam m^3/s (1 liter/detik)
diameter_mm = np.array([25, 40, 50, 65, 80, 100], dtype=float)
diameter_m = diameter_mm / 1000.0

# ============================================================
# 2. PERHITUNGAN BERDASARKAN PERSAMAAN KONTINUITAS
# ============================================================
luas_m2 = np.pi * diameter_m**2 / 4.0
kecepatan_ms = Q / luas_m2

hasil = pd.DataFrame(
    {
        "Diameter (mm)": diameter_mm.astype(int),
        "Diameter (m)": diameter_m,
        "Luas penampang (m2)": luas_m2,
        "Kecepatan rata-rata (m/s)": kecepatan_ms,
        "Debit hasil (m3/s)": luas_m2 * kecepatan_ms,
    }
)

print("\nSIMULASI 2D PENGARUH DIAMETER PIPA")
print(f"Debit tetap: {Q:.6f} m^3/s\n")
print(hasil.to_string(index=False, float_format=lambda x: f"{x:.6f}"))

folder_output = Path(__file__).resolve().parent
csv_path = folder_output / "hasil_simulasi_2d_diameter_pipa.csv"
hasil.to_csv(csv_path, index=False)
print(f"\nTabel hasil disimpan: {csv_path.name}")

# ============================================================
# 3. MENYIAPKAN GAMBAR 2D
# ============================================================
fig, ax = plt.subplots(figsize=(13, 8))
fig.canvas.manager.set_window_title("Simulasi 2D Diameter Pipa")

ax.set_xlim(0, 14.2)
ax.set_ylim(-1.5, 11.8)
ax.set_aspect("auto")
ax.axis("off")

fig.suptitle(
    "SIMULASI 2D: PENGARUH DIAMETER PIPA TERHADAP KECEPATAN ALIRAN AIR",
    fontsize=15,
    fontweight="bold",
    y=0.97,
)
ax.text(
    7.1,
    11.15,
    "Debit tetap  Q = 0,001 m³/s     |     Persamaan kontinuitas: Q = A × v̄",
    ha="center",
    va="center",
    fontsize=12,
    bbox={"boxstyle": "round,pad=0.45", "facecolor": "#e8f4ff", "edgecolor": "#5b9bd5"},
)

x_start = 2.25
pipe_length = 9.15
x_end = x_start + pipe_length
particle_count = 13
spacing = pipe_length / particle_count
initial_x = x_start + np.arange(particle_count) * spacing

# Nilai skala visual kecepatan. Rasio antarkecepatan tetap sama dengan hasil teori.
visual_speed_scale = 5.0  # satuan gambar per detik untuk setiap 1 m/s
frame_interval_ms = 40
dt = frame_interval_ms / 1000.0

# Posisi vertikal masing-masing skenario
lane_centers = np.linspace(9.55, 0.55, len(diameter_mm))
scatters = []

for i, (diameter, velocity, center_y) in enumerate(
    zip(diameter_mm, kecepatan_ms, lane_centers)
):
    # Tinggi saluran hanya representasi visual; luas fisik tetap lingkaran.
    pipe_height = 0.48 + (diameter / diameter_mm.max()) * 0.72
    bottom = center_y - pipe_height / 2.0

    # Latar air di dalam pipa
    water = Rectangle(
        (x_start, bottom),
        pipe_length,
        pipe_height,
        facecolor="#bde8ff",
        edgecolor="#176b9b",
        linewidth=2.0,
        alpha=0.9,
        zorder=1,
    )
    ax.add_patch(water)

    # Garis tipis di dalam air untuk memberi kesan aliran
    ax.plot(
        [x_start + 0.12, x_end - 0.12],
        [center_y, center_y],
        color="#6cc8f2",
        linewidth=1.0,
        alpha=0.65,
        zorder=2,
    )

    # Label diameter dan kecepatan tiap skenario
    ax.text(
        0.15,
        center_y,
        f"D = {int(diameter)} mm",
        ha="left",
        va="center",
        fontsize=10,
        fontweight="bold",
    )
    ax.text(
        12.05,
        center_y,
        f"v̄ = {velocity:.3f} m/s",
        ha="left",
        va="center",
        fontsize=10,
        color="#123c5a",
        fontweight="bold",
    )

    # Panah menunjukkan arah aliran
    arrow = FancyArrowPatch(
        (x_end + 0.05, center_y),
        (x_end + 0.48, center_y),
        arrowstyle="-|>",
        mutation_scale=15,
        linewidth=1.5,
        color="#075b9a",
        zorder=4,
    )
    ax.add_patch(arrow)

    # Partikel air: pipa berdiameter kecil bergerak lebih cepat.
    # Posisi awal dibuat merata di sepanjang tiap saluran.
    y_jitter = np.linspace(-pipe_height * 0.22, pipe_height * 0.22, particle_count)
    scatter = ax.scatter(
        initial_x,
        center_y + y_jitter,
        s=25,
        color="#087fc1",
        edgecolors="white",
        linewidths=0.45,
        zorder=5,
    )
    scatters.append((scatter, velocity, center_y, y_jitter))

# Keterangan bagian bawah
ax.text(
    7.1,
    -0.45,
    "Pipa kecil: partikel bergerak lebih cepat     |     Pipa besar: partikel bergerak lebih lambat",
    ha="center",
    va="center",
    fontsize=10,
    bbox={"boxstyle": "round,pad=0.4", "facecolor": "#f1f8fc", "edgecolor": "#9ecae1"},
)
ax.text(
    7.1,
    -1.05,
    "Ilustrasi 2D berdasarkan v̄ = Q/A; bukan simulasi CFD. Tinggi saluran hanya ilustratif.",
    ha="center",
    va="center",
    fontsize=9,
    color="#555555",
)

# Simpan gambar awal sebagai pratinjau statis
preview_path = folder_output / "pratinjau_simulasi_2d_pipa.png"
fig.savefig(preview_path, dpi=160, bbox_inches="tight")

# ============================================================
# 4. ANIMASI PARTIKEL AIR
# ============================================================
def update(frame):
    """Perbarui posisi partikel pada setiap frame animasi."""
    elapsed = frame * dt
    for scatter, velocity, center_y, y_jitter in scatters:
        distance = velocity * visual_speed_scale * elapsed
        new_x = x_start + np.mod((initial_x - x_start) + distance, pipe_length)
        new_y = center_y + y_jitter
        scatter.set_offsets(np.column_stack((new_x, new_y)))
    return [item[0] for item in scatters]


ani = FuncAnimation(
    fig,
    update,
    interval=frame_interval_ms,
    blit=True,
    cache_frame_data=False,
)

print(f"Pratinjau gambar disimpan: {preview_path.name}")
print("Jendela animasi akan terbuka. Tutup jendela grafik untuk mengakhiri program.")

plt.tight_layout(rect=(0, 0.02, 1, 0.93))
plt.show()
