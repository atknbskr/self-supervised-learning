# 🌐 Web Arayüzü Kullanım Kılavuzu

## 🚀 Hızlı Başlangıç

### 1. Gerekli Paketleri Yükleyin

```powershell
python -m pip install gradio
```

Veya tüm paketleri:

```powershell
python -m pip install -r requirements.txt
```

### 2. Linear Classifier'ı Eğitin (İlk Kez)

Eğer daha önce linear probing yapmadıysanız:

```powershell
python linear_probe.py
```

Bu, web arayüzü için gerekli classifier'ı oluşturur.

### 3. Web Arayüzünü Başlatın

**Yöntem 1: Batch Dosyası ile (Kolay)**
```powershell
start_web_interface.bat
```

**Yöntem 2: Python ile**
```powershell
python app.py
```

### 4. Tarayıcıda Açın

Arayüz otomatik olarak açılır. Eğer açılmazsa:

- Tarayıcınızda şu adrese gidin: `http://localhost:7860`
- Veya terminal'de gösterilen URL'yi kullanın

## 📱 Arayüz Özellikleri

### Ana Özellikler:

1. **Model Yükleme**
   - "Modeli Yükle" butonuna tıklayın
   - Model ve classifier yüklenir

2. **Görüntü Yükleme**
   - Sürükle-bırak ile görüntü yükleyin
   - Veya "Browse" butonuna tıklayın
   - Veya örnek görüntülerden birini seçin

3. **Tahmin Yapma**
   - Görüntü yüklendikten sonra otomatik tahmin yapılır
   - Veya "Tahmin Et" butonuna tıklayın

4. **Sonuçlar**
   - En yüksek tahmin gösterilir
   - Tüm sınıflar için olasılık yüzdeleri gösterilir

## 🎯 Kullanım Senaryoları

### Senaryo 1: Yeni Görüntü Test Etme

1. Kampüste çektiğiniz bir görüntüyü yükleyin
2. Model otomatik olarak sınıflandırır
3. Sonuçları görün

### Senaryo 2: Model Performansını Test Etme

1. Test görüntülerini yükleyin
2. Tahminleri kontrol edin
3. Doğruluğu değerlendirin

## 🔧 Sorun Giderme

### "Model bulunamadı" Hatası

**Çözüm:**
```powershell
python train_simclr.py
```

### "Linear classifier eğitilmemiş" Uyarısı

**Çözüm:**
```powershell
python linear_probe.py
```

### Port Zaten Kullanılıyor

**Çözüm:** `app.py` dosyasında port numarasını değiştirin:
```python
demo.launch(server_port=7861)  # Farklı port
```

### Görüntü Yüklenmiyor

**Çözüm:**
- Görüntü formatını kontrol edin (PNG, JPG, JPEG)
- Görüntü boyutunu kontrol edin (çok büyük olmamalı)

## 📊 Özellikler

- ✅ Kolay kullanım
- ✅ Sürükle-bırak görüntü yükleme
- ✅ Otomatik tahmin
- ✅ Tüm sınıflar için olasılık gösterimi
- ✅ Örnek görüntüler
- ✅ Modern ve temiz arayüz

## 🌍 İnternet Üzerinden Paylaşma

Arayüzü internet üzerinden paylaşmak için:

```python
demo.launch(share=True)
```

Bu, geçici bir public URL oluşturur.

## 💡 İpuçları

1. **İlk kullanım:** Önce "Modeli Yükle" butonuna tıklayın
2. **Hızlı test:** Örnek görüntüleri kullanın
3. **Performans:** CPU'da biraz yavaş olabilir, sabırlı olun
4. **Görüntü kalitesi:** Daha iyi görüntüler = daha iyi tahminler

## 🎨 Arayüz Görünümü

Arayüz şunları içerir:
- Model yükleme butonu
- Görüntü yükleme alanı
- Tahmin butonu
- Sonuçlar bölümü
- Örnek görüntüler

## ✅ Hazır!

Arayüzü başlattığınızda tarayıcıda görüntü sınıflandırma yapabilirsiniz! 🚀

