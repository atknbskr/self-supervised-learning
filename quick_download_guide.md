# Hızlı Görüntü İndirme Kılavuzu

## ✅ Demo Görüntüler Silindi!

90 demo görüntü başarıyla silindi. Şimdi gerçek görüntüleri ekleyin.

## 🚀 Hızlı İndirme Yöntemleri

### Yöntem 1: Unsplash (En Kolay - Önerilen)

1. **Classroom (100 görüntü):**
   - https://unsplash.com/s/photos/classroom
   - Sayfayı kaydırın, görüntüleri sağ tıklayıp "Resmi farklı kaydet" ile indirin
   - `data/labeled/classroom/` klasörüne kaydedin

2. **Corridor (100 görüntü):**
   - https://unsplash.com/s/photos/corridor
   - `data/labeled/corridor/` klasörüne kaydedin

3. **Lab (100 görüntü):**
   - https://unsplash.com/s/photos/laboratory
   - `data/labeled/lab/` klasörüne kaydedin

4. **Cafeteria (100 görüntü):**
   - https://unsplash.com/s/photos/cafeteria
   - `data/labeled/cafeteria/` klasörüne kaydedin

### Yöntem 2: Pexels (Alternatif)

- Classroom: https://www.pexels.com/search/classroom/
- Corridor: https://www.pexels.com/search/corridor/
- Laboratory: https://www.pexels.com/search/laboratory/
- Cafeteria: https://www.pexels.com/search/cafeteria/

### Yöntem 3: Toplu İndirme (Chrome Extension)

1. Chrome'a "Image Downloader" extension'ını yükleyin
2. Unsplash veya Pexels sayfasına gidin
3. Extension'ı açın ve tüm görüntüleri seçin
4. Toplu indirin ve klasörlere yerleştirin

### Yöntem 4: Google Images (Manuel)

1. Google'da arama yapın:
   - "classroom interior" → classroom için
   - "corridor hallway" → corridor için
   - "science laboratory" → lab için
   - "cafeteria dining hall" → cafeteria için

2. Görüntüleri sağ tıklayıp indirin
3. İlgili klasörlere kaydedin

## 📁 Klasör Yapısı

```
data/
├── labeled/
│   ├── classroom/     ← 100 görüntü buraya
│   ├── corridor/      ← 100 görüntü buraya
│   ├── lab/          ← 100 görüntü buraya
│   └── cafeteria/    ← 100 görüntü buraya
└── unlabeled/        ← 200-500 kampüs görüntüsü buraya
```

## ⚡ Hızlı Başlangıç

1. **İlk 50 görüntüyü indirin** (test için yeterli)
2. **Eğitimi başlatın:** `python train_simclr.py`
3. **Kalan görüntüleri eklerken eğitim devam eder**

## 💡 İpuçları

- **Minimum:** Her sınıf için 50 görüntü (çalışır ama daha az doğru)
- **Önerilen:** Her sınıf için 100 görüntü
- **İdeal:** Her sınıf için 200+ görüntü (daha iyi sonuçlar)

- **Unlabeled görüntüler:** Kampüste çektiğiniz herhangi bir görüntü
- **Ne kadar fazla o kadar iyi:** 500+ unlabeled görüntü önerilir

## 🔍 Görüntü Kontrolü

Görüntüleri ekledikten sonra kontrol edin:

```powershell
# PowerShell'de
(Get-ChildItem data\labeled\classroom\*.png).Count
(Get-ChildItem data\labeled\corridor\*.png).Count
(Get-ChildItem data\labeled\lab\*.png).Count
(Get-ChildItem data\labeled\cafeteria\*.png).Count
(Get-ChildItem data\unlabeled\*.png).Count
```

## ✅ Hazır Olduğunuzda

Görüntüleri ekledikten sonra:

```powershell
python train_simclr.py
```

Eğitim başlayacak!

