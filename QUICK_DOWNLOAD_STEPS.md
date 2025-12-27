# 🚀 Unsplash'tan Hızlı Toplu İndirme Adımları

## Yöntem 1: Browser Extension (ÖNERİLEN - En Kolay)

### Adım 1: Extension Yükle
1. Chrome Web Store'a gidin
2. "Image Downloader" veya "Download All Images" arayın
3. Extension'ı yükleyin

### Adım 2: Görüntüleri İndir
1. Unsplash sayfasındayken (classroom, corridor, vb.)
2. Extension ikonuna tıklayın
3. Tüm görüntüleri seçin
4. "Download" butonuna tıklayın
5. İndirilen görüntüleri `data/labeled/classroom/` klasörüne taşıyın

## Yöntem 2: Manuel (Hızlı)

### Adım 1: İlk 50 Görüntüyü İndirin
1. Her görüntüye sağ tıklayın
2. "Resmi farklı kaydet" seçin
3. `data/labeled/classroom/` klasörüne kaydedin
4. İsim: `classroom_0001.png`, `classroom_0002.png`, vb.

### Adım 2: Test Eğitimi Başlatın
```powershell
python train_simclr.py
```

### Adım 3: Kalan Görüntüleri Ekleyin
Eğitim devam ederken kalan görüntüleri ekleyebilirsiniz.

## Yöntem 3: API Key ile Otomatik

### Adım 1: API Key Al
1. https://unsplash.com/developers adresine gidin
2. Ücretsiz hesap oluşturun
3. "New Application" oluşturun
4. API Key'inizi kopyalayın

### Adım 2: Script Çalıştır
```powershell
python unsplash_bulk_downloader.py --api_key YOUR_API_KEY --num_images 100
```

Tüm sınıflar için:
```powershell
python unsplash_bulk_downloader.py --api_key YOUR_API_KEY --class all --num_images 100
```

## ⚡ Hızlı Başlangıç (Minimum)

**Sadece 50 görüntü yeterli test için!**

1. İlk 50 classroom görüntüsünü manuel indirin
2. Eğitimi başlatın: `python train_simclr.py`
3. Sistem çalıştığını görün
4. Sonra kalan görüntüleri ekleyin

## 📋 İndirme Listesi

- [ ] Classroom: 100 görüntü → `data/labeled/classroom/`
- [ ] Corridor: 100 görüntü → `data/labeled/corridor/`
- [ ] Lab: 100 görüntü → `data/labeled/lab/`
- [ ] Cafeteria: 100 görüntü → `data/labeled/cafeteria/`
- [ ] Unlabeled: 200+ görüntü → `data/unlabeled/`

## ✅ Kontrol

Görüntüleri ekledikten sonra kontrol edin:

```powershell
(Get-ChildItem data\labeled\classroom\*.png).Count
```

100 görüntü görmelisiniz!

