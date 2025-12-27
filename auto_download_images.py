"""
Otomatik görüntü indirme scripti
Test için sentetik görüntüler oluşturur
"""
import os
import random
import numpy as np
from PIL import Image
from config import Config

# Ücretsiz görüntü URL'leri (örnek - gerçek kullanım için daha fazla URL gerekir)
IMAGE_URLS = {
    'classroom': [
        # Bu URL'ler örnek - gerçek kullanım için daha fazla kaynak gerekir
    ],
    'corridor': [],
    'lab': [],
    'cafeteria': []
}


def create_synthetic_images(class_name, num_images=100):
    """Sentetik görüntüler oluştur (geçici çözüm)"""
    class_dir = os.path.join(Config.LABELED_DATA_DIR, class_name)
    os.makedirs(class_dir, exist_ok=True)
    
    # Her sınıf için farklı renk tonları
    base_colors = {
        'classroom': [180, 160, 140],  # Kahverengi ton
        'corridor': [150, 150, 180],   # Mavi ton
        'lab': [140, 180, 160],        # Yeşil ton
        'cafeteria': [200, 180, 140]  # Sarı ton
    }
    
    base_color = base_colors.get(class_name, [128, 128, 128])
    
    print(f"  {class_name} icin {num_images} goruntu olusturuluyor...")
    
    for i in range(num_images):
        # Base color'a rastgele varyasyon ekle
        img_array = []
        for y in range(224):
            row = []
            for x in range(224):
                # Gradient ve noise ekle
                noise = random.randint(-40, 40)
                r = max(0, min(255, base_color[0] + noise + int((x+y)/10)))
                g = max(0, min(255, base_color[1] + noise + int((x-y)/10)))
                b = max(0, min(255, base_color[2] + noise + int((y-x)/10)))
                row.append([r, g, b])
            img_array.append(row)
        
        import numpy as np
        img_array = np.array(img_array, dtype=np.uint8)
        img = Image.fromarray(img_array)
        
        save_path = os.path.join(class_dir, f"{class_name}_{i+1:04d}.png")
        img.save(save_path)
        
        if (i + 1) % 20 == 0:
            print(f"    {i+1}/{num_images} tamamlandi...")
    
    print(f"  [OK] {num_images} {class_name} goruntu olusturuldu")

def download_images_auto():
    """Otomatik görüntü indirme (şimdilik sentetik görüntüler oluşturur)"""
    print("="*60)
    print("OTOMATIK GORUNTU INDIRME")
    print("="*60)
    print("\nNot: Gercek goruntuler icin API key gerekir.")
    print("Simdilik test icin sentetik goruntuler olusturuluyor...")
    print("(Gercek goruntuleri manuel olarak ekleyebilirsiniz)\n")
    
    classes = ['classroom', 'corridor', 'lab', 'cafeteria']
    
    for class_name in classes:
        print(f"\n{class_name.upper()} goruntuleri...")
        create_synthetic_images(class_name, num_images=100)
    
    # Unlabeled görüntüler
    print(f"\nUNLABELED goruntuler...")
    unlabeled_dir = Config.UNLABELED_DATA_DIR
    os.makedirs(unlabeled_dir, exist_ok=True)
    
    # Karışık renklerle unlabeled görüntüler
    for i in range(200):
        img_array = []
        base_color = [random.randint(100, 200) for _ in range(3)]
        for y in range(224):
            row = []
            for x in range(224):
                noise = random.randint(-50, 50)
                r = max(0, min(255, base_color[0] + noise))
                g = max(0, min(255, base_color[1] + noise))
                b = max(0, min(255, base_color[2] + noise))
                row.append([r, g, b])
            img_array.append(row)
        
        img_array = np.array(img_array, dtype=np.uint8)
        img = Image.fromarray(img_array)
        save_path = os.path.join(unlabeled_dir, f"unlabeled_{i+1:04d}.png")
        img.save(save_path)
        
        if (i + 1) % 50 == 0:
            print(f"  {i+1}/200 tamamlandi...")
    
    print(f"\n[OK] 200 unlabeled goruntu olusturuldu")
    
    print("\n" + "="*60)
    print("GORUNTULER HAZIR!")
    print("="*60)
    print("\nSimdi egitimi baslatabilirsiniz:")
    print("  python train_simclr.py")
    print("\nNot: Gercek kampüs goruntuleri ile degistirmeyi unutmayin!")

if __name__ == "__main__":
    download_images_auto()

