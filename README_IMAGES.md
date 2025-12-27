# Görüntü İndirme Durumu

## ✅ Şu Anda Olan

- **400 labeled görüntü** (her sınıf için 100) - Sentetik/test görüntüleri
- **200 unlabeled görüntü** - Sentetik/test görüntüleri

## ⚠️ Önemli Not

Şu anda oluşturulan görüntüler **sentetik/test görüntüleridir**. Gerçek kampüs görüntüleri ile değiştirmeniz önerilir.

## 🎯 Gerçek Görüntüler İçin

### Seçenek 1: Manuel İndirme (En Kolay)

1. **Unsplash'tan indirin:**
   - Classroom: https://unsplash.com/s/photos/classroom
   - Corridor: https://unsplash.com/s/photos/corridor  
   - Laboratory: https://unsplash.com/s/photos/laboratory
   - Cafeteria: https://unsplash.com/s/photos/cafeteria

2. **Görüntüleri klasörlere kopyalayın:**
   - `data/labeled/classroom/` → classroom görüntüleri
   - `data/labeled/corridor/` → corridor görüntüleri
   - `data/labeled/lab/` → lab görüntüleri
   - `data/labeled/cafeteria/` → cafeteria görüntüleri

### Seçenek 2: API Key ile Otomatik İndirme

1. **Pexels API Key alın:** https://www.pexels.com/api/
2. **Komutu çalıştırın:**
   ```powershell
   python download_campus_images.py --pexels_key YOUR_KEY --num_images 100
   ```

### Seçenek 3: Şimdilik Test Edin

Sentetik görüntülerle de eğitim yapabilirsiniz (test amaçlı):

```powershell
python train_simclr.py
```

Sonuçlar gerçek görüntüler kadar iyi olmayacaktır, ancak sistemin çalıştığını görmek için yeterlidir.

## 📊 Görüntü İstatistikleri

Mevcut görüntü sayısını kontrol etmek için:

```powershell
# PowerShell'de
(Get-ChildItem data\labeled\classroom\*.png).Count
(Get-ChildItem data\labeled\corridor\*.png).Count
(Get-ChildItem data\labeled\lab\*.png).Count
(Get-ChildItem data\labeled\cafeteria\*.png).Count
(Get-ChildItem data\unlabeled\*.png).Count
```

## ✅ Sonraki Adım

Görüntüler hazır! Eğitimi başlatabilirsiniz:

```powershell
python train_simclr.py
```

