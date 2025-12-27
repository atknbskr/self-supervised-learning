# 🚀 Şimdi Ne Yapmalısınız?

## ✅ Yapılanlar
- Görüntüler yüklendi (classroom klasöründe çok sayıda görüntü var)
- Proje hazır

## 📋 Şimdi Yapılacaklar

### 1️⃣ Eğitimi Başlatın

Terminal'de şu komutu çalıştırın:

```powershell
python train_simclr.py
```

**Ne göreceksiniz:**
- Terminal'de canlı eğitim ilerlemesi
- Her epoch için loss değeri
- İlerleme çubuğu
- Örnek çıktı:
  ```
  Epoch 1/100
  Training: 100%|████████| 15/15 [00:45<00:00, loss=2.15]
  Average loss: 2.1456
  ```

### 2️⃣ Model Performansını Test Edin

Eğitim tamamlandıktan sonra:

```powershell
python linear_probe.py
```

**Ne göreceksiniz:**
- Terminal'de accuracy değerleri
- Örnek: "Final Test Accuracy: 0.85" (%85 doğru)
- Confusion matrix oluşturulur

### 3️⃣ Embedding Görselleştirmesi

```powershell
python visualize_embeddings.py
```

**Ne göreceksiniz:**
- t-SNE ve UMAP görselleri oluşturulur
- Aynı sınıftan görüntüler cluster'lar oluşturur

### 4️⃣ Sonuçları Görüntüleyin

**Yöntem 1: Otomatik Açma**
```powershell
python view_results.py
```
Tüm görseller otomatik açılır!

**Yöntem 2: Manuel Açma**
Windows Explorer'da `results/` klasörüne gidin:
- `simclr_training_loss.png` - Eğitim loss grafiği
- `linear_probe_training_curves.png` - Accuracy eğrileri
- `linear_probe_confusion_matrix.png` - Hangi sınıflar doğru tahmin edildi
- `embeddings_tsne.png` - Embedding görselleştirmesi
- `embeddings_umap.png` - UMAP görselleştirmesi

**Yöntem 3: Komut Satırı**
```powershell
start results\simclr_training_loss.png
start results\linear_probe_training_curves.png
start results\embeddings_tsne.png
```

## 📊 Modelin Çalışmasını Nerede Göreceksiniz?

### ✅ Terminal'de (Canlı)
- Eğitim sırasında loss değerleri
- Accuracy değerleri
- İlerleme çubuğu

### ✅ Görsellerde (results/ klasörü)
- **Training Loss Grafiği** → Loss azalıyor mu?
- **Accuracy Eğrileri** → Performans artıyor mu?
- **Confusion Matrix** → Hangi sınıflar doğru?
- **Embedding Görselleri** → Sınıflar ayrılmış mı?

## ⏱️ Ne Kadar Sürer?

- **SimCLR Eğitimi:** 30 dakika - 2 saat (veri miktarına göre)
- **Linear Probing:** 5-15 dakika
- **Görselleştirme:** 2-5 dakika

## 💡 İpuçları

1. **İlk test:** 10 epoch ile başlayın (hızlı test)
   ```powershell
   python train_simclr.py --epochs 10
   ```

2. **Tam eğitim:** 100 epoch (daha iyi sonuçlar)
   ```powershell
   python train_simclr.py --epochs 100
   ```

3. **Eğitim sırasında:** Terminal'i kapatmayın, loss'u izleyin

4. **Sonuçları görmek için:** `results/` klasörünü açın

## 🎯 Hemen Başlayın!

```powershell
python train_simclr.py
```

Eğitim başladığında terminal'de canlı olarak göreceksiniz! 🚀

