#24343031_DEALEXA FATIKA DZIKRA

import cv2
import numpy as np
import matplotlib.pyplot as plt

# ============================================
# 1. BACA CITRA HASIL DIGITALISASI
# ============================================

image_path = "Eksplorasi Digitalisasi Citra/foto_saya.jpeg"   # Ganti dengan nama file kamu
img = cv2.imread(image_path)

if img is None:
    print("Gambar tidak ditemukan!")
    exit()

print("=== REPRESENTASI MATRIKS DAN VEKTOR ===")

# ============================================
# 2. REPRESENTASI MATRIKS (5x5 piksel pertama)
# ============================================

print("\nMatriks 5x5 piksel pertama:")
print(img[0:5, 0:5])

# ============================================
# 3. REPRESENTASI VEKTOR (FLATTEN)
# ============================================

vector = img.flatten()
print("\n10 elemen pertama dalam bentuk vektor:")
print(vector[:10])

print("\nPerbedaan:")
print("- Matriks mempertahankan struktur baris dan kolom.")
print("- Vektor adalah data yang diratakan menjadi 1 dimensi.")

# ============================================
# 4. ANALISIS PARAMETER CITRA
# ============================================

print("\n=== ANALISIS PARAMETER CITRA ===")

height, width, channels = img.shape
resolution = width * height
aspect_ratio = width / height
bit_depth = img.dtype.itemsize * 8
memory_bytes = img.size * img.dtype.itemsize

print(f"Resolusi Spasial     : {width} x {height}")
print(f"Total Piksel         : {resolution:,}")
print(f"Jumlah Channel       : {channels}")
print(f"Bit Depth            : {bit_depth}-bit")
print(f"Aspect Ratio         : {aspect_ratio:.2f}")
print(f"Ukuran Memori        : {memory_bytes/1024:.2f} KB")
print(f"                      {memory_bytes/(1024*1024):.2f} MB")

# ============================================
# 5. SIMULASI PERUBAHAN RESOLUSI & BIT DEPTH
# ============================================

print("\n=== SIMULASI PERUBAHAN ===")

new_width = width * 2
new_height = height * 2
new_resolution = new_width * new_height

new_bit_depth = bit_depth // 2

new_memory = new_resolution * channels * (new_bit_depth // 8)

print(f"Resolusi baru (2x)       : {new_width} x {new_height}")
print(f"Bit depth baru (½)       : {new_bit_depth}-bit")
print(f"Perkiraan memori baru    : {new_memory/1024/1024:.2f} MB")

# ============================================
# 6. MANIPULASI DASAR CITRA
# ============================================

print("\n=== MANIPULASI DASAR CITRA ===")

# Cropping (ambil bagian tengah)
crop = img[height//4:height//2, width//4:width//2]

# Resizing
resize = cv2.resize(img, (300, 300))

# Flipping horizontal
flip = cv2.flip(img, 1)

# ============================================
# 7. TAMPILKAN HASIL
# ============================================

images = [img, crop, resize, flip]
titles = ["Original", "Cropping", "Resizing (300x300)", "Flipping Horizontal"]

plt.figure(figsize=(10,8))

for i in range(4):
    plt.subplot(2,2,i+1)
    plt.imshow(cv2.cvtColor(images[i], cv2.COLOR_BGR2RGB))
    plt.title(titles[i])
    plt.axis("off")

plt.tight_layout()
plt.show()

print("\n=== PROGRAM SELESAI ===")
