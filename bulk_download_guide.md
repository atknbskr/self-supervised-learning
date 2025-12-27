# Unsplash'tan Toplu Görüntü İndirme Kılavuzu

## 🚀 En Kolay Yöntem: Browser Extension

### Chrome/Edge için:

1. **"Image Downloader" Extension'ını yükleyin:**
   - Chrome Web Store: https://chrome.google.com/webstore/search/image%20downloader
   - Veya "Download All Images" extension'ı

2. **Kullanım:**
   - Unsplash sayfasındayken extension'ı açın
   - Tüm görüntüleri seçin
   - "Download Selected" butonuna tıklayın
   - Görüntüleri `data/labeled/classroom/` klasörüne kaydedin

### Alternatif Extension'lar:

- **Image Downloader** (Chrome)
- **Download All Images** (Chrome/Firefox)
- **Bulk Image Downloader** (Chrome)

## 📥 Manuel Toplu İndirme

### Yöntem 1: Sağ Tık Yöntemi (Hızlı)

1. Her görüntüye sağ tıklayın
2. "Resmi farklı kaydet" seçin
3. `data/labeled/classroom/` klasörüne kaydedin
4. İsimlendirme: `classroom_0001.png`, `classroom_0002.png`, vb.

### Yöntem 2: Görüntüyü Açıp İndirme

1. Görüntüye tıklayın (büyük halini açın)
2. Sağ üstteki "Download" butonuna tıklayın
3. Klasöre kaydedin

## 🤖 Otomatik Script (API Key ile)

Unsplash API key'iniz varsa otomatik indirme yapabilirsiniz:

1. **API Key alın:** https://unsplash.com/developers
2. **Script'i çalıştırın:**
   ```powershell
   python download_campus_images.py --unsplash_key YOUR_KEY --num_images 100
   ```

## ⚡ Hızlı İpucu

**İlk 50 görüntüyü indirin** - Test için yeterli!
- Eğitimi başlatın
- Kalan görüntüleri indirirken eğitim devam eder

## 📁 Kaydetme Yeri

Tüm görüntüleri şu klasörlere kaydedin:

- `data/labeled/classroom/` → Classroom görüntüleri
- `data/labeled/corridor/` → Corridor görüntüleri  
- `data/labeled/lab/` → Lab görüntüleri
- `data/labeled/cafeteria/` → Cafeteria görüntüleri
- `data/unlabeled/` → Kampüs görüntüleri

## ✅ Kontrol

Görüntüleri ekledikten sonra:

```powershell
# PowerShell'de görüntü sayısını kontrol et
(Get-ChildItem data\labeled\classroom\*.png).Count
```

