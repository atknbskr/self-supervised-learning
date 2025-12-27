# Görüntü İndirme Yardımcı Kılavuzu

## Demo Görüntüleri Silme

```powershell
python download_campus_images.py --clear_demo
```

## Otomatik İndirme (API Key ile)

### Pexels API Key ile:
1. https://www.pexels.com/api/ adresinden ücretsiz API key alın
2. Komutu çalıştırın:
```powershell
python download_campus_images.py --pexels_key YOUR_PEXELS_KEY --num_images 100
```

### Unsplash API Key ile:
1. https://unsplash.com/developers adresinden API key alın
2. Komutu çalıştırın:
```powershell
python download_campus_images.py --unsplash_key YOUR_UNSPLASH_KEY --num_images 100
```

## Manuel İndirme (Önerilen)

API key olmadan da görüntüleri manuel olarak indirebilirsiniz:

### 1. Ücretsiz Görüntü Kaynakları:

**Unsplash (Önerilen):**
- Classroom: https://unsplash.com/s/photos/classroom
- Corridor: https://unsplash.com/s/photos/corridor
- Laboratory: https://unsplash.com/s/photos/laboratory
- Cafeteria: https://unsplash.com/s/photos/cafeteria

**Pexels:**
- Classroom: https://www.pexels.com/search/classroom/
- Corridor: https://www.pexels.com/search/corridor/
- Laboratory: https://www.pexels.com/search/laboratory/
- Cafeteria: https://www.pexels.com/search/cafeteria/

**Pixabay:**
- https://pixabay.com/images/search/classroom/
- https://pixabay.com/images/search/corridor/
- https://pixabay.com/images/search/laboratory/
- https://pixabay.com/images/search/cafeteria/

### 2. İndirme Adımları:

1. Yukarıdaki linklerden birine gidin
2. Görüntüleri tek tek indirin veya toplu indirme extension'ı kullanın
3. Her sınıf için 100 görüntü indirin
4. Görüntüleri şu klasörlere kaydedin:
   - `data/labeled/classroom/` → classroom görüntüleri
   - `data/labeled/corridor/` → corridor görüntüleri
   - `data/labeled/lab/` → lab görüntüleri
   - `data/labeled/cafeteria/` → cafeteria görüntüleri

### 3. Unlabeled Görüntüler:

Kampüste çektiğiniz görüntüleri `data/unlabeled/` klasörüne ekleyin:
- Binalar
- Koridorlar
- Odalar
- Dış mekanlar
- En az 200-500 görüntü önerilir

## Toplu İndirme İçin Browser Extension'ları

- **Image Downloader** (Chrome/Edge)
- **Download All Images** (Firefox)
- **Bulk Image Downloader** (Chrome)

Bu extension'lar sayfadaki tüm görüntüleri toplu olarak indirmenize yardımcı olur.

## Görüntü Formatı

- Format: JPG, PNG (her ikisi de çalışır)
- Boyut: Herhangi bir boyut (otomatik 224x224'e resize edilir)
- Minimum: Her sınıf için en az 50 görüntü
- Önerilen: Her sınıf için 100 görüntü

## Kontrol

Görüntüleri ekledikten sonra kontrol edin:

```powershell
# Her klasördeki görüntü sayısını kontrol et
dir data\labeled\classroom\*.png | measure
dir data\labeled\corridor\*.png | measure
dir data\labeled\lab\*.png | measure
dir data\labeled\cafeteria\*.png | measure
```

