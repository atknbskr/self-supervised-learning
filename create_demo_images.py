"""
Demo görüntüleri oluştur - Test için basit renkli görüntüler
Gerçek kampüs görüntüleri ekleyene kadar test için kullanılabilir
"""
import os
import numpy as np
from PIL import Image
from config import Config

def create_demo_images(num_images=50, output_dir=None):
    """
    Test için basit demo görüntüleri oluştur
    
    Args:
        num_images: Oluşturulacak görüntü sayısı
        output_dir: Çıktı klasörü (varsayılan: data/unlabeled)
    """
    if output_dir is None:
        output_dir = Config.UNLABELED_DATA_DIR
    
    # Klasörü oluştur
    os.makedirs(output_dir, exist_ok=True)
    
    print(f"Creating {num_images} demo images in {output_dir}...")
    
    for i in range(num_images):
        # Rastgele renkli görüntü oluştur (224x224)
        # Farklı renkler ve desenler için
        img_array = np.random.randint(0, 256, (224, 224, 3), dtype=np.uint8)
        
        # Bazı görüntülere gradient ekle
        if i % 3 == 0:
            x = np.linspace(0, 255, 224)
            y = np.linspace(0, 255, 224)
            X, Y = np.meshgrid(x, y)
            img_array[:, :, 0] = X.astype(np.uint8)
            img_array[:, :, 1] = Y.astype(np.uint8)
            img_array[:, :, 2] = (255 - X).astype(np.uint8)
        elif i % 3 == 1:
            # Dairesel desen
            center = 112
            y, x = np.ogrid[:224, :224]
            mask = (x - center)**2 + (y - center)**2
            img_array[:, :, 0] = (mask % 50).astype(np.uint8)
            img_array[:, :, 1] = ((mask + 25) % 50).astype(np.uint8)
            img_array[:, :, 2] = ((mask + 50) % 50).astype(np.uint8)
        
        # PIL Image'e dönüştür ve kaydet
        img = Image.fromarray(img_array)
        img_path = os.path.join(output_dir, f"demo_image_{i+1:04d}.png")
        img.save(img_path)
        
        if (i + 1) % 10 == 0:
            print(f"  Created {i+1}/{num_images} images...")
    
    print(f"\n[OK] Successfully created {num_images} demo images in {output_dir}")
    print(f"\nNote: These are synthetic images for testing.")
    print(f"Replace them with real campus images when available.")


def create_labeled_demo_images(num_per_class=10, output_dir=None):
    """
    Etiketlenmiş demo görüntüleri oluştur (her sınıf için)
    
    Args:
        num_per_class: Her sınıf için görüntü sayısı
        output_dir: Çıktı klasörü (varsayılan: data/labeled)
    """
    if output_dir is None:
        output_dir = Config.LABELED_DATA_DIR
    
    # Sınıf isimleri
    classes = ['classroom', 'corridor', 'lab', 'cafeteria']
    
    print(f"\nCreating labeled demo images...")
    
    for class_idx, class_name in enumerate(classes):
        class_dir = os.path.join(output_dir, class_name)
        os.makedirs(class_dir, exist_ok=True)
        
        # Her sınıf için farklı renk tonları
        base_colors = [
            [200, 150, 100],  # classroom - kahverengi ton
            [150, 150, 200],  # corridor - mavi ton
            [100, 200, 150],  # lab - yeşil ton
            [200, 200, 100],  # cafeteria - sarı ton
        ]
        
        base_color = base_colors[class_idx]
        
        for i in range(num_per_class):
            # Base color'a rastgele varyasyon ekle
            img_array = np.random.randint(
                [max(0, c-50) for c in base_color],
                [min(255, c+50) for c in base_color],
                (224, 224, 3)
            ).astype(np.uint8)
            
            # Biraz desen ekle
            noise = np.random.randint(-30, 30, (224, 224, 3))
            img_array = np.clip(img_array.astype(int) + noise, 0, 255).astype(np.uint8)
            
            img = Image.fromarray(img_array)
            img_path = os.path.join(class_dir, f"{class_name}_{i+1:04d}.png")
            img.save(img_path)
        
        print(f"  Created {num_per_class} images for class '{class_name}'")
    
    print(f"\n[OK] Successfully created labeled demo images in {output_dir}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Create demo images for testing')
    parser.add_argument('--unlabeled', type=int, default=50,
                        help='Number of unlabeled demo images to create')
    parser.add_argument('--labeled', type=int, default=10,
                        help='Number of labeled images per class')
    parser.add_argument('--skip_labeled', action='store_true',
                        help='Skip creating labeled demo images')
    
    args = parser.parse_args()
    
    print("="*60)
    print("Creating Demo Images for Testing")
    print("="*60)
    
    # Unlabeled images
    create_demo_images(num_images=args.unlabeled)
    
    # Labeled images
    if not args.skip_labeled:
        create_labeled_demo_images(num_per_class=args.labeled)
    
    print("\n" + "="*60)
    print("Demo images created successfully!")
    print("="*60)
    print("\nYou can now run:")
    print("  python train_simclr.py")
    print("\nNote: Replace demo images with real campus images when available.")

