"""
Demo görüntüleri silme scripti
"""
import os
from config import Config

def clear_demo_images():
    """Demo görüntüleri sil"""
    print("="*60)
    print("DEMO GORUNTULERI SILINIYOR")
    print("="*60)
    
    deleted_count = 0
    
    # Unlabeled demo görüntüleri
    unlabeled_dir = Config.UNLABELED_DATA_DIR
    if os.path.exists(unlabeled_dir):
        demo_files = [f for f in os.listdir(unlabeled_dir) if f.startswith('demo_image_')]
        for file in demo_files:
            file_path = os.path.join(unlabeled_dir, file)
            try:
                os.remove(file_path)
                deleted_count += 1
            except Exception as e:
                print(f"  Hata: {file} silinemedi - {str(e)}")
        if demo_files:
            print(f"\n[OK] {len(demo_files)} unlabeled demo goruntu silindi")
    
    # Labeled demo görüntüleri
    labeled_dir = Config.LABELED_DATA_DIR
    if os.path.exists(labeled_dir):
        classes = ['classroom', 'corridor', 'lab', 'cafeteria']
        for class_name in classes:
            class_dir = os.path.join(labeled_dir, class_name)
            if os.path.exists(class_dir):
                demo_files = [f for f in os.listdir(class_dir) 
                             if f.startswith(f'{class_name}_') or f.startswith('demo_')]
                for file in demo_files:
                    file_path = os.path.join(class_dir, file)
                    try:
                        os.remove(file_path)
                        deleted_count += 1
                    except Exception as e:
                        print(f"  Hata: {file} silinemedi - {str(e)}")
                if demo_files:
                    print(f"[OK] {len(demo_files)} {class_name} demo goruntu silindi")
    
    print("\n" + "="*60)
    print(f"TOPLAM {deleted_count} DEMO GORUNTU SILINDI")
    print("="*60)
    print("\nSimdi gercek goruntuleri ekleyebilirsiniz:")
    print("1. Her sinif icin 100 goruntu indirin")
    print("2. Goruntuleri ilgili klasorlere kaydedin:")
    print(f"   - data/labeled/classroom/")
    print(f"   - data/labeled/corridor/")
    print(f"   - data/labeled/lab/")
    print(f"   - data/labeled/cafeteria/")
    print(f"   - data/unlabeled/ (en az 200-500 goruntu)")
    print("\nDetayli talimatlar icin: download_helper.md dosyasina bakin")

if __name__ == "__main__":
    clear_demo_images()

