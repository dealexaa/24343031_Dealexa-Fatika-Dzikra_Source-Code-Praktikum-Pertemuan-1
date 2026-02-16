#24343031_DEALEXA FATIKA DZIKRA

import cv2
import numpy as np
import matplotlib.pyplot as plt

def analyze_my_image(image_path):
    """Analyze your own image"""
    
    img = cv2.imread(image_path)
    
    if img is None:
        print("Gambar tidak ditemukan!")
        return None
    
    print("=== ANALISIS CITRA PRIBADI ===")
    
    # 1️⃣ Dimensi & Resolusi
    height, width, channels = img.shape
    resolution = width * height
    print(f"Dimensi        : {width} x {height}")
    print(f"Channels       : {channels}")
    print(f"Resolusi       : {resolution:,} pixels")
    
    # 2️⃣ Aspect Ratio
    aspect_ratio = width / height
    print(f"Aspect Ratio   : {aspect_ratio:.2f}")
    
    # 3️⃣ Konversi Grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    print("\nPerbandingan Ukuran:")
    print(f"Ukuran Color   : {img.size * img.dtype.itemsize:,} bytes")
    print(f"Ukuran Gray    : {gray.size * gray.dtype.itemsize:,} bytes")
    
    # 4️⃣ Statistik
    print("\nStatistik Grayscale:")
    print(f"Mean           : {gray.mean():.2f}")
    print(f"Std Dev        : {gray.std():.2f}")
    print(f"Min            : {gray.min()}")
    print(f"Max            : {gray.max()}")
    
    # 5️⃣ Histogram Semua Channel
    colors = ('b', 'g', 'r')
    plt.figure(figsize=(12,5))
    
    plt.subplot(1,2,1)
    plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    plt.title("Original Image")
    plt.axis('off')
    
    plt.subplot(1,2,2)
    for i, color in enumerate(colors):
        hist = cv2.calcHist([img], [i], None, [256], [0,256])
        plt.plot(hist, color=color)
    plt.title("Histogram RGB")
    plt.xlabel("Intensity")
    plt.ylabel("Frequency")
    
    plt.tight_layout()
    plt.show()
    
    analysis_results = {
        "width": width,
        "height": height,
        "resolution": resolution,
        "aspect_ratio": aspect_ratio,
        "mean": gray.mean(),
        "std": gray.std(),
        "min": gray.min(),
        "max": gray.max()
    }
    
    return analysis_results


# 🔹 Jalankan
hasil = analyze_my_image("foto_saya.png")
print("\nHasil Analisis:", hasil)
