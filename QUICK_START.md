# Hızlı Başlangıç Kılavuzu

## Adım 1: Python Kurulumu
Python 3.10 veya 3.11 kurulu olmalı. Kurulu değilse:
- [Python 3.11.9 İndir](https://www.python.org/downloads/release/python-3119/)
- Kurulum sırasında **"Add Python to PATH"** seçeneğini işaretleyin

## Adım 2: Paketleri Kurun
```powershell
python -m pip install -r requirements.txt
```

## Adım 3: Klasörleri Oluşturun
```powershell
python setup_directories.py
```

## Adım 4: Demo Görüntüleri Oluşturun (Test İçin)
Gerçek görüntüleriniz yoksa test için demo görüntüler oluşturun:
```powershell
python create_demo_images.py --unlabeled 50 --labeled 10
```

## Adım 5: Eğitimi Başlatın
```powershell
python train_simclr.py
```

## Gerçek Görüntüler İçin

### Unlabeled Görüntüler
Kampüste çektiğiniz etiketlenmemiş görüntüleri `data/unlabeled/` klasörüne koyun:
- Binalar
- Koridorlar
- Lablar
- Kafeteryalar
- vb.

### Labeled Görüntüler
Etiketlenmiş görüntüleri sınıf klasörlerine koyun:
```
data/labeled/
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

## Tam Pipeline Çalıştırma
Tüm adımları otomatik çalıştırmak için:
```powershell
python run_full_pipeline.py
```

## Sorun Giderme

### "pip is not recognized" hatası
```powershell
python -m pip install -r requirements.txt
```

### "No images found" hatası
```powershell
python create_demo_images.py
```

### GPU kullanımı
GPU varsa otomatik kullanılır. CPU'da da çalışır ancak daha yavaş olur.

