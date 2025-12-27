# Model Sonuçlarını Görüntüleme Kılavuzu

## Oluşturulan Görseller

Modelinizi görmek için `results/` klasöründeki görselleri açabilirsiniz:

### 1. SimCLR Eğitim Sonuçları
- **`results/simclr_training_loss.png`** - Eğitim sırasında loss'un nasıl azaldığını gösterir

### 2. Linear Probing Sonuçları
- **`results/linear_probe_training_curves.png`** - Linear probing eğitim eğrileri (loss ve accuracy)
- **`results/linear_probe_confusion_matrix.png`** - Hangi sınıfların doğru tahmin edildiğini gösterir

### 3. Embedding Görselleştirmeleri
- **`results/embeddings_tsne.png`** - t-SNE ile embedding'lerin 2D görselleştirmesi
- **`results/embeddings_umap.png`** - UMAP ile embedding'lerin 2D görselleştirmesi

Bu görsellerde aynı sınıftan görüntüler birbirine yakın cluster'lar oluşturmalı.

## Sonuçları Görüntüleme Yöntemleri

### Yöntem 1: Otomatik Açma (Önerilen)
```powershell
python view_results.py
```
Bu script tüm görselleri otomatik olarak açacaktır.

### Yöntem 2: Manuel Açma
Windows Explorer'da `results/` klasörüne gidin ve PNG dosyalarını çift tıklayarak açın.

### Yöntem 3: Komut Satırından Açma
```powershell
# Windows'ta
start results\simclr_training_loss.png
start results\linear_probe_training_curves.png
start results\embeddings_tsne.png
```

## Sonuçları Anlama

### Training Loss Grafiği
- Loss'un zamanla azalması modelin öğrendiğini gösterir
- Düşük ve stabil loss = iyi eğitim

### Confusion Matrix
- Köşegen üzerindeki değerler = doğru tahminler
- Köşegen dışındaki değerler = yanlış tahminler
- Daha fazla değer köşegende olmalı

### Embedding Görselleştirmeleri
- Aynı renkteki noktalar = aynı sınıf
- İyi öğrenilmiş model = sınıflar ayrı cluster'lar oluşturur
- Kötü öğrenilmiş model = tüm noktalar karışık

## Baseline Karşılaştırması

Baseline modeli de eğitmek için:
```powershell
python train_baseline.py --epochs 20
```

Sonra karşılaştırma yapmak için:
```powershell
python compare_results.py --linear_probe_acc 0.625 --baseline_acc 0.50
```

## İpuçları

1. **Daha iyi sonuçlar için:**
   - Daha fazla unlabeled görüntü ekleyin
   - Daha fazla labeled görüntü ekleyin
   - Daha uzun eğitim (daha fazla epoch)

2. **Gerçek görüntüler:**
   - Demo görüntüleri gerçek kampüs görüntüleriyle değiştirin
   - Daha fazla çeşitlilik = daha iyi öğrenme

3. **GPU kullanımı:**
   - GPU varsa otomatik kullanılır
   - CPU'da da çalışır ama daha yavaş

