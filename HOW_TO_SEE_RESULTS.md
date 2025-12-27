# Model Sonuçlarını Görme Kılavuzu

## 🎯 Modelin Çalışmasını Nerede Göreceksiniz?

### 1. Eğitim Sırasında (Konsol/Terminal)

Eğitim başladığında terminal'de şunları göreceksiniz:
- Her epoch için loss değeri
- İlerleme çubuğu (progress bar)
- Eğitim süresi

**Örnek çıktı:**
```
Epoch 1/100
Training: 100%|████████| 15/15 [00:45<00:00, loss=2.15]
Average loss: 2.1456
```

### 2. Eğitim Sonrası Görseller (results/ klasörü)

Eğitim tamamlandığında `results/` klasöründe şu görseller oluşur:

#### 📊 SimCLR Eğitim Sonuçları:
- **`simclr_training_loss.png`** 
  - Eğitim sırasında loss'un nasıl azaldığını gösterir
  - Düşen eğri = model öğreniyor ✅

#### 📈 Linear Probing Sonuçları:
- **`linear_probe_training_curves.png`**
  - Train ve test accuracy eğrileri
  - Yükselen eğri = daha iyi performans ✅

- **`linear_probe_confusion_matrix.png`**
  - Hangi sınıfların doğru tahmin edildiğini gösterir
  - Köşegen üzerindeki değerler = doğru tahminler ✅

#### 🎨 Embedding Görselleştirmeleri:
- **`embeddings_tsne.png`**
  - t-SNE ile 2D görselleştirme
  - Aynı renkteki noktalar = aynı sınıf
  - İyi öğrenme = ayrı cluster'lar ✅

- **`embeddings_umap.png`**
  - UMAP ile 2D görselleştirme
  - Daha iyi cluster görünümü

#### 📊 Karşılaştırma:
- **`comparison.png`**
  - Self-supervised vs Baseline karşılaştırması
  - Hangi yöntem daha iyi?

### 3. Model Dosyaları (checkpoints/ klasörü)

- **`simclr_final.pth`** - Eğitilmiş model
- **`simclr_epoch_10.pth`** - Ara checkpoint'ler

## 🚀 Adım Adım: Modelin Çalışmasını Görme

### Adım 1: Eğitimi Başlatın
```powershell
python train_simclr.py
```

**Ne göreceksiniz:**
- Terminal'de canlı eğitim ilerlemesi
- Her epoch'ta loss değeri
- Checkpoint kayıt mesajları

### Adım 2: Linear Probing (Model Performansı)
```powershell
python linear_probe.py
```

**Ne göreceksiniz:**
- Terminal'de accuracy değerleri
- Train/Test accuracy karşılaştırması
- Confusion matrix
- **Sonuç:** "Final Test Accuracy: 0.XX" (örn: 0.85 = %85 doğru)

### Adım 3: Embedding Görselleştirme
```powershell
python visualize_embeddings.py
```

**Ne göreceksiniz:**
- Terminal'de embedding çıkarımı
- t-SNE ve UMAP görselleri otomatik oluşur
- `results/` klasöründe PNG dosyaları

### Adım 4: Sonuçları Görüntüleme

**Yöntem 1: Otomatik Açma**
```powershell
python view_results.py
```
Tüm görseller otomatik açılır!

**Yöntem 2: Manuel Açma**
Windows Explorer'da `results/` klasörüne gidin ve PNG dosyalarını açın.

**Yöntem 3: Komut Satırı**
```powershell
start results\simclr_training_loss.png
start results\linear_probe_training_curves.png
start results\embeddings_tsne.png
```

## 📊 Sonuçları Anlama

### ✅ İyi Sonuçlar:
- **Loss azalıyor** → Model öğreniyor
- **Accuracy yükseliyor** → Performans artıyor
- **Confusion matrix'te köşegen yüksek** → Doğru tahminler
- **Embedding'lerde ayrı cluster'lar** → Sınıflar ayrılmış

### ❌ Kötü Sonuçlar:
- **Loss sabit/dalgalanıyor** → Model öğrenemiyor
- **Accuracy düşük** → Daha fazla veri/epoch gerekli
- **Embedding'ler karışık** → Model yeterince öğrenmemiş

## ⏱️ Ne Kadar Sürer?

- **SimCLR Eğitimi:** 30 dakika - 2 saat (veri miktarına göre)
- **Linear Probing:** 5-15 dakika
- **Görselleştirme:** 2-5 dakika

## 💡 İpuçları

1. **Eğitim sırasında:** Terminal'i kapatmayın, loss'u izleyin
2. **Sonuçları görmek için:** `results/` klasörünü açın
3. **Daha iyi sonuçlar için:** Daha fazla görüntü ekleyin
4. **Hızlı test:** İlk 10 epoch'u çalıştırıp sonuçları kontrol edin

## 🎯 Hemen Başlayın!

```powershell
python train_simclr.py
```

Eğitim başladığında terminal'de canlı olarak göreceksiniz! 🚀

