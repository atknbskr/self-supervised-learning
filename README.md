# Self-Supervised Learning on Campus Dataset

Bu proje, etiketlenmemiş kampüs görüntüleri üzerinde self-supervised learning (SimCLR) uygulayarak, sınırlı etiketli veri ile daha iyi performans elde etmeyi amaçlamaktadır.

## Proje Özeti

Bu proje, aşağıdaki bileşenleri içermektedir:

1. **SimCLR ile Self-Supervised Learning**: Etiketlenmemiş kampüs görüntüleri üzerinde contrastive learning
2. **Güçlü Veri Augmentasyonu**: Random crops, flips, color jitter, blur
3. **Linear Probing**: Dondurulmuş backbone üzerinde basit bir sınıflandırıcı eğitimi
4. **Baseline Karşılaştırması**: Sıfırdan eğitilmiş model ile karşılaştırma
5. **Embedding Görselleştirme**: t-SNE ve UMAP ile embedding cluster'larının görselleştirilmesi

## Kurulum

### Gereksinimler

**Python Kurulumu:**

Windows'ta Python kurulu değilse önce Python'u indirip kurun:

1. **Önerilen Versiyon: Python 3.10 veya 3.11**
   - Python 3.10: [İndir](https://www.python.org/downloads/release/python-31011/)
   - Python 3.11: [İndir](https://www.python.org/downloads/release/python-3119/)
   - Python 3.12: [İndir](https://www.python.org/downloads/release/python-3127/) (alternatif)

2. **Kurulum sırasında önemli:**
   - ✅ **"Add Python to PATH"** seçeneğini mutlaka işaretleyin
   - ✅ "Install for all users" seçeneğini de işaretleyebilirsiniz

3. **Kurulumdan sonra:**
   - Terminal/PowerShell'i kapatıp yeniden açın
   - `python --version` komutu ile kurulumu kontrol edin

Kurulum için aşağıdaki komutlardan birini deneyin:

```bash
# Python 3 ile (önerilen)
python -m pip install -r requirements.txt

# Veya Python Launcher ile
py -m pip install -r requirements.txt

# Eğer yukarıdakiler çalışmazsa, pip doğrudan kurulu olabilir
pip install -r requirements.txt
```

**Not**: Windows'ta genellikle `python -m pip` veya `py -m pip` komutları çalışır.

### Klasör Yapısını Oluşturma

Projeyi çalıştırmadan önce gerekli klasörleri oluşturun:

```bash
python setup_directories.py
```

Bu script, gerekli tüm klasörleri ve örnek sınıf klasörlerini oluşturacaktır.

### Test İçin Demo Görüntüleri Oluşturma

Gerçek kampüs görüntüleriniz hazır değilse, test için demo görüntüleri oluşturabilirsiniz:

```bash
python create_demo_images.py --unlabeled 50 --labeled 10
```

Bu komut:
- `data/unlabeled/` klasörüne 50 demo görüntü oluşturur
- `data/labeled/` klasöründeki her sınıf için 10 görüntü oluşturur

**Not**: Demo görüntüler sentetiktir. Gerçek kampüs görüntüleriniz hazır olduğunda bunları değiştirin.

### Veri Yapısı

Projeyi çalıştırmadan önce veri klasörlerini oluşturun:

```
data/
├── unlabeled/          # Etiketlenmemiş kampüs görüntüleri
│   ├── image1.jpg
│   ├── image2.jpg
│   └── ...
└── labeled/            # Etiketlenmiş görüntüler (küçük subset)
    ├── classroom/
    │   ├── img1.jpg
    │   └── ...
    ├── corridor/
    │   ├── img1.jpg
    │   └── ...
    ├── lab/
    │   ├── img1.jpg
    │   └── ...
    └── cafeteria/
        ├── img1.jpg
        └── ...
```

**Not**: Etiketlenmiş veriler klasör yapısında olmalıdır (her sınıf için ayrı klasör).

## Hızlı Başlangıç

Tüm pipeline'ı tek seferde çalıştırmak için:

```bash
python run_full_pipeline.py
```

Bu script sırasıyla:
1. SimCLR eğitimini
2. Linear probing'i
3. Baseline eğitimini
4. Embedding görselleştirmesini
çalıştırır.

## Kullanım

### 1. Self-Supervised Learning (SimCLR) Eğitimi

Etiketlenmemiş veriler üzerinde SimCLR modelini eğitin:

```bash
python train_simclr.py --data_dir data/unlabeled --epochs 100 --batch_size 32
```

Parametreler:
- `--data_dir`: Etiketlenmemiş görüntülerin bulunduğu klasör
- `--epochs`: Eğitim epoch sayısı (varsayılan: 100)
- `--batch_size`: Batch boyutu (varsayılan: 32)
- `--lr`: Learning rate (varsayılan: 0.0003)

Checkpoint'ler `checkpoints/` klasörüne kaydedilir.

### 2. Linear Probing

Eğitilmiş SimCLR modeli üzerinde linear probing yapın:

```bash
python linear_probe.py --checkpoint checkpoints/simclr_final.pth --labeled_data_dir data/labeled --epochs 50
```

Parametreler:
- `--checkpoint`: Eğitilmiş SimCLR modelinin yolu
- `--labeled_data_dir`: Etiketlenmiş görüntülerin bulunduğu klasör
- `--epochs`: Linear probing için epoch sayısı (varsayılan: 50)
- `--lr`: Learning rate (varsayılan: 0.001)

### 3. Baseline Model Eğitimi

Sıfırdan eğitilmiş baseline model:

```bash
python train_baseline.py --labeled_data_dir data/labeled --epochs 50
```

Parametreler:
- `--labeled_data_dir`: Etiketlenmiş görüntülerin bulunduğu klasör
- `--epochs`: Eğitim epoch sayısı (varsayılan: 50)
- `--lr`: Learning rate (varsayılan: 0.001)
- `--backbone`: Model mimarisi (resnet18 veya resnet50)

### 4. Embedding Görselleştirme

Eğitilmiş modelin embedding'lerini t-SNE veya UMAP ile görselleştirin:

```bash
python visualize_embeddings.py --checkpoint checkpoints/simclr_final.pth --labeled_data_dir data/labeled --method both
```

Parametreler:
- `--checkpoint`: Eğitilmiş SimCLR modelinin yolu
- `--labeled_data_dir`: Etiketlenmiş görüntülerin bulunduğu klasör
- `--method`: Görselleştirme yöntemi (tsne, umap, veya both)
- `--max_samples`: Görselleştirilecek maksimum örnek sayısı (varsayılan: 500)

### 5. Sonuçları Karşılaştırma

Linear probing ve baseline sonuçlarını karşılaştırın:

```bash
python compare_results.py --linear_probe_acc 0.85 --baseline_acc 0.72
```

## Sonuçlar

Tüm sonuçlar `results/` klasörüne kaydedilir:

- `simclr_training_loss.png`: SimCLR eğitim loss'u
- `linear_probe_training_curves.png`: Linear probing eğitim eğrileri
- `linear_probe_confusion_matrix.png`: Linear probing confusion matrix
- `baseline_training_curves.png`: Baseline eğitim eğrileri
- `baseline_confusion_matrix.png`: Baseline confusion matrix
- `embeddings_tsne.png`: t-SNE embedding görselleştirmesi
- `embeddings_umap.png`: UMAP embedding görselleştirmesi
- `comparison.png`: Sonuç karşılaştırması

## Yapılandırma

`config.py` dosyasından aşağıdaki parametreleri değiştirebilirsiniz:

- `EMBEDDING_DIM`: Embedding boyutu (varsayılan: 128)
- `PROJECTION_DIM`: Projection head boyutu (varsayılan: 64)
- `BATCH_SIZE`: Batch boyutu (varsayılan: 32)
- `NUM_EPOCHS`: SimCLR eğitim epoch sayısı (varsayılan: 100)
- `TEMPERATURE`: Contrastive loss temperature parametresi (varsayılan: 0.07)
- `IMAGE_SIZE`: Görüntü boyutu (varsayılan: 224)

## Beklenen Sonuçlar

Self-supervised pretraining ile:
- Sınırlı etiketli veri ile daha iyi performans
- Daha iyi embedding cluster'ları
- Baseline modelden daha yüksek accuracy

## Proje Yapısı

```
.
├── config.py                  # Yapılandırma dosyası
├── train_simclr.py           # SimCLR eğitim scripti
├── linear_probe.py           # Linear probing scripti
├── train_baseline.py         # Baseline eğitim scripti
├── visualize_embeddings.py   # Embedding görselleştirme
├── compare_results.py        # Sonuç karşılaştırma
├── run_full_pipeline.py     # Tüm pipeline'ı çalıştırma
├── setup_directories.py      # Klasör yapısını oluşturma
├── requirements.txt          # Python gereksinimleri
├── .gitignore               # Git ignore dosyası
├── models/
│   ├── __init__.py
│   └── simclr.py            # SimCLR model implementasyonu
├── data/
│   ├── __init__.py
│   ├── dataset.py           # Dataset sınıfları
│   └── augmentation.py      # Data augmentation
├── checkpoints/             # Eğitilmiş modeller (oluşturulacak)
├── results/                 # Sonuçlar ve görselleştirmeler (oluşturulacak)
└── data/                    # Veri klasörleri (oluşturulacak)
    ├── unlabeled/           # Etiketlenmemiş görüntüler
    └── labeled/             # Etiketlenmiş görüntüler
        ├── classroom/
        ├── corridor/
        ├── lab/
        └── cafeteria/
```

## Notlar

- GPU kullanımı önerilir (CUDA). CPU'da da çalışır ancak daha yavaş olacaktır.
- Etiketlenmemiş veri ne kadar fazla olursa, self-supervised learning o kadar iyi çalışır.
- Etiketlenmiş veri küçük bir subset olmalıdır (örneğin, her sınıftan 50-100 görüntü).
- Eğitim süresi veri miktarına ve GPU'ya bağlıdır.

## Referanslar

- SimCLR: [A Simple Framework for Contrastive Learning of Visual Representations](https://arxiv.org/abs/2002.05709)
- BYOL: [Bootstrap Your Own Latent](https://arxiv.org/abs/2006.07733)

## Lisans

Bu proje eğitim amaçlıdır.

