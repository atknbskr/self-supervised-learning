"""
Kampüs görüntülerini indirme scripti
Ücretsiz dataset'lerden veya web'den görüntü indirir
"""
import os
import requests
from urllib.parse import urlparse
import time
from PIL import Image
import io
from config import Config

# Ücretsiz görüntü kaynakları (örnek URL'ler - gerçek kullanım için API key gerekebilir)
IMAGE_SOURCES = {
    'classroom': [
        # Unsplash API (ücretsiz, API key gerekir)
        # "https://api.unsplash.com/search/photos?query=classroom&per_page=100&client_id=YOUR_KEY"
    ],
    'corridor': [
        # "https://api.unsplash.com/search/photos?query=corridor&per_page=100&client_id=YOUR_KEY"
    ],
    'lab': [
        # "https://api.unsplash.com/search/photos?query=laboratory&per_page=100&client_id=YOUR_KEY"
    ],
    'cafeteria': [
        # "https://api.unsplash.com/search/photos?query=cafeteria&per_page=100&client_id=YOUR_KEY"
    ]
}

def download_image_from_url(url, save_path, timeout=10):
    """URL'den görüntü indir"""
    try:
        response = requests.get(url, timeout=timeout, stream=True)
        response.raise_for_status()
        
        # Görüntüyü kontrol et
        img = Image.open(io.BytesIO(response.content))
        img = img.convert('RGB')
        
        # Boyutlandır ve kaydet
        img = img.resize((224, 224), Image.Resampling.LANCZOS)
        img.save(save_path, 'PNG')
        return True
    except Exception as e:
        print(f"  Hata: {url} - {str(e)}")
        return False

def download_from_pexels(class_name, num_images=100, api_key=None):
    """Pexels'tan görüntü indir (API key gerekir)"""
    if not api_key:
        print(f"  Pexels API key gerekli. https://www.pexels.com/api/ adresinden alabilirsiniz.")
        return False
    
    headers = {'Authorization': api_key}
    search_terms = {
        'classroom': 'classroom',
        'corridor': 'corridor hallway',
        'lab': 'laboratory science',
        'cafeteria': 'cafeteria dining hall'
    }
    
    search_term = search_terms.get(class_name, class_name)
    url = f"https://api.pexels.com/v1/search?query={search_term}&per_page={min(num_images, 80)}"
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()
        
        class_dir = os.path.join(Config.LABELED_DATA_DIR, class_name)
        os.makedirs(class_dir, exist_ok=True)
        
        downloaded = 0
        for i, photo in enumerate(data.get('photos', [])):
            if downloaded >= num_images:
                break
            
            img_url = photo['src']['large']
            save_path = os.path.join(class_dir, f"{class_name}_{downloaded+1:04d}.png")
            
            if download_image_from_url(img_url, save_path):
                downloaded += 1
                print(f"  [{downloaded}/{num_images}] İndirildi: {save_path}")
                time.sleep(0.5)  # Rate limiting
        
        return downloaded
    except Exception as e:
        print(f"  Pexels API hatası: {str(e)}")
        return 0

def download_from_unsplash(class_name, num_images=100, api_key=None):
    """Unsplash'tan görüntü indir (API key gerekir)"""
    if not api_key:
        print(f"  Unsplash API key gerekli. https://unsplash.com/developers adresinden alabilirsiniz.")
        return False
    
    headers = {'Authorization': f'Client-ID {api_key}'}
    search_terms = {
        'classroom': 'classroom',
        'corridor': 'corridor hallway',
        'lab': 'laboratory science',
        'cafeteria': 'cafeteria dining'
    }
    
    search_term = search_terms.get(class_name, class_name)
    url = f"https://api.unsplash.com/search/photos?query={search_term}&per_page={min(num_images, 30)}"
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        data = response.json()
        
        class_dir = os.path.join(Config.LABELED_DATA_DIR, class_name)
        os.makedirs(class_dir, exist_ok=True)
        
        downloaded = 0
        for i, photo in enumerate(data.get('results', [])):
            if downloaded >= num_images:
                break
            
            img_url = photo['urls']['regular']
            save_path = os.path.join(class_dir, f"{class_name}_{downloaded+1:04d}.png")
            
            if download_image_from_url(img_url, save_path):
                downloaded += 1
                print(f"  [{downloaded}/{num_images}] İndirildi: {save_path}")
                time.sleep(0.5)
        
        return downloaded
    except Exception as e:
        print(f"  Unsplash API hatası: {str(e)}")
        return 0

def clear_demo_images():
    """Demo görüntüleri sil"""
    print("Demo görüntüleri siliniyor...")
    
    # Unlabeled demo görüntüleri
    unlabeled_dir = Config.UNLABELED_DATA_DIR
    if os.path.exists(unlabeled_dir):
        demo_files = [f for f in os.listdir(unlabeled_dir) if f.startswith('demo_image_')]
        for file in demo_files:
            os.remove(os.path.join(unlabeled_dir, file))
        print(f"  {len(demo_files)} unlabeled demo görüntü silindi")
    
    # Labeled demo görüntüleri
    labeled_dir = Config.LABELED_DATA_DIR
    if os.path.exists(labeled_dir):
        classes = ['classroom', 'corridor', 'lab', 'cafeteria']
        total_deleted = 0
        for class_name in classes:
            class_dir = os.path.join(labeled_dir, class_name)
            if os.path.exists(class_dir):
                demo_files = [f for f in os.listdir(class_dir) if f.startswith(f'{class_name}_') or f.startswith('demo_')]
                for file in demo_files:
                    os.remove(os.path.join(class_dir, file))
                total_deleted += len(demo_files)
        print(f"  {total_deleted} labeled demo görüntü silindi")
    
    print("Demo görüntüler temizlendi!\n")

def provide_manual_instructions():
    """Manuel indirme talimatları ver"""
    print("="*60)
    print("MANUEL GÖRÜNTÜ İNDİRME TALİMATLARI")
    print("="*60)
    print("\nHer sınıf için 100 görüntü indirmeniz gerekiyor:")
    print("\n1. CLASSROOM (Sınıf):")
    print("   - Google'da 'classroom interior' arayın")
    print("   - Unsplash: https://unsplash.com/s/photos/classroom")
    print("   - Pexels: https://www.pexels.com/search/classroom/")
    print("   - Görüntüleri 'data/labeled/classroom/' klasörüne kaydedin")
    
    print("\n2. CORRIDOR (Koridor):")
    print("   - Google'da 'corridor hallway' arayın")
    print("   - Unsplash: https://unsplash.com/s/photos/corridor")
    print("   - Pexels: https://www.pexels.com/search/corridor/")
    print("   - Görüntüleri 'data/labeled/corridor/' klasörüne kaydedin")
    
    print("\n3. LAB (Laboratuvar):")
    print("   - Google'da 'laboratory science' arayın")
    print("   - Unsplash: https://unsplash.com/s/photos/laboratory")
    print("   - Pexels: https://www.pexels.com/search/laboratory/")
    print("   - Görüntüleri 'data/labeled/lab/' klasörüne kaydedin")
    
    print("\n4. CAFETERIA (Kafeterya):")
    print("   - Google'da 'cafeteria dining hall' arayın")
    print("   - Unsplash: https://unsplash.com/s/photos/cafeteria")
    print("   - Pexels: https://www.pexels.com/search/cafeteria/")
    print("   - Görüntüleri 'data/labeled/cafeteria/' klasörüne kaydedin")
    
    print("\n5. UNLABELED (Etiketlenmemiş):")
    print("   - Kampüste çektiğiniz herhangi bir görüntü")
    print("   - Binalar, koridorlar, odalar, dış mekanlar")
    print("   - Görüntüleri 'data/unlabeled/' klasörüne kaydedin")
    print("   - En az 200-500 görüntü önerilir")
    
    print("\n" + "="*60)
    print("OTOMATİK İNDİRME İÇİN:")
    print("="*60)
    print("API key'lerle otomatik indirme yapabilirsiniz:")
    print("1. Pexels: https://www.pexels.com/api/")
    print("2. Unsplash: https://unsplash.com/developers")
    print("\nAPI key'lerinizi aldıktan sonra:")
    print("  python download_campus_images.py --pexels_key YOUR_KEY")
    print("  python download_campus_images.py --unsplash_key YOUR_KEY")

if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Kampüs görüntülerini indir')
    parser.add_argument('--pexels_key', type=str, help='Pexels API key')
    parser.add_argument('--unsplash_key', type=str, help='Unsplash API key')
    parser.add_argument('--clear_demo', action='store_true', help='Demo görüntüleri sil')
    parser.add_argument('--num_images', type=int, default=100, help='Her sınıf için görüntü sayısı')
    
    args = parser.parse_args()
    
    if args.clear_demo:
        clear_demo_images()
    
    if args.pexels_key or args.unsplash_key:
        classes = ['classroom', 'corridor', 'lab', 'cafeteria']
        
        for class_name in classes:
            print(f"\n{class_name.upper()} görüntüleri indiriliyor...")
            
            if args.pexels_key:
                downloaded = download_from_pexels(class_name, args.num_images, args.pexels_key)
                if downloaded < args.num_images and args.unsplash_key:
                    remaining = args.num_images - downloaded
                    download_from_unsplash(class_name, remaining, args.unsplash_key)
            elif args.unsplash_key:
                download_from_unsplash(class_name, args.num_images, args.unsplash_key)
    else:
        # API key yoksa talimatları göster
        if args.clear_demo:
            clear_demo_images()
        provide_manual_instructions()

