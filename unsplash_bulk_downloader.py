"""
Unsplash'tan toplu görüntü indirme scripti
API key ile çalışır
"""
import os
import requests
import time
from PIL import Image
import io
from config import Config

def download_from_unsplash(class_name, num_images=100, api_key=None):
    """
    Unsplash API kullanarak görüntü indir
    
    Args:
        class_name: Sınıf adı (classroom, corridor, lab, cafeteria)
        num_images: İndirilecek görüntü sayısı
        api_key: Unsplash API key
    """
    if not api_key:
        print("HATA: Unsplash API key gerekli!")
        print("API key almak icin: https://unsplash.com/developers")
        print("Ucretsiz hesap acabilirsiniz.")
        return 0
    
    # Arama terimleri
    search_terms = {
        'classroom': 'classroom',
        'corridor': 'corridor hallway',
        'lab': 'laboratory science',
        'cafeteria': 'cafeteria dining'
    }
    
    search_term = search_terms.get(class_name, class_name)
    
    # Klasör oluştur
    class_dir = os.path.join(Config.LABELED_DATA_DIR, class_name)
    os.makedirs(class_dir, exist_ok=True)
    
    headers = {
        'Authorization': f'Client-ID {api_key}'
    }
    
    print(f"\n{class_name.upper()} goruntuleri indiriliyor...")
    print(f"Arama terimi: {search_term}")
    
    downloaded = 0
    page = 1
    
    while downloaded < num_images:
        # API çağrısı
        url = f"https://api.unsplash.com/search/photos"
        params = {
            'query': search_term,
            'page': page,
            'per_page': min(30, num_images - downloaded),
            'orientation': 'landscape'  # Yatay görüntüler
        }
        
        try:
            response = requests.get(url, headers=headers, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            results = data.get('results', [])
            if not results:
                print("  Daha fazla goruntu bulunamadi.")
                break
            
            for photo in results:
                if downloaded >= num_images:
                    break
                
                # Görüntü URL'i
                img_url = photo['urls']['regular']  # veya 'full' daha yüksek kalite
                
                # İndir
                try:
                    img_response = requests.get(img_url, timeout=10, stream=True)
                    img_response.raise_for_status()
                    
                    # Görüntüyü işle
                    img = Image.open(io.BytesIO(img_response.content))
                    img = img.convert('RGB')
                    img = img.resize((224, 224), Image.Resampling.LANCZOS)
                    
                    # Kaydet
                    save_path = os.path.join(class_dir, f"{class_name}_{downloaded+1:04d}.png")
                    img.save(save_path, 'PNG')
                    
                    downloaded += 1
                    print(f"  [{downloaded}/{num_images}] Indirildi: {photo.get('id', 'unknown')}")
                    
                    # Rate limiting (Unsplash API limit: 50 requests/hour for free tier)
                    time.sleep(1)
                    
                except Exception as e:
                    print(f"  Hata (goruntu indirme): {str(e)}")
                    continue
            
            page += 1
            
            # Rate limiting
            if page > 1:
                time.sleep(2)
                
        except requests.exceptions.RequestException as e:
            print(f"  API hatasi: {str(e)}")
            break
        except Exception as e:
            print(f"  Hata: {str(e)}")
            break
    
    print(f"\n[OK] {downloaded} {class_name} goruntu indirildi")
    return downloaded


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Unsplash\'tan toplu goruntu indir')
    parser.add_argument('--api_key', type=str, required=True,
                        help='Unsplash API key (https://unsplash.com/developers)')
    parser.add_argument('--class', type=str, 
                        choices=['classroom', 'corridor', 'lab', 'cafeteria', 'all'],
                        default='all',
                        help='Hangi sinif icin indirilecek')
    parser.add_argument('--num_images', type=int, default=100,
                        help='Her sinif icin goruntu sayisi')
    
    args = parser.parse_args()
    
    print("="*60)
    print("UNSPLASH TOPLU GORUNTU INDIRME")
    print("="*60)
    
    if args.class == 'all':
        classes = ['classroom', 'corridor', 'lab', 'cafeteria']
    else:
        classes = [args.class]
    
    total_downloaded = 0
    for class_name in classes:
        downloaded = download_from_unsplash(
            class_name, 
            args.num_images, 
            args.api_key
        )
        total_downloaded += downloaded
        time.sleep(5)  # Rate limiting için bekle
    
    print("\n" + "="*60)
    print(f"TOPLAM {total_downloaded} GORUNTU INDIRILDI")
    print("="*60)
    print("\nSimdi egitimi baslatabilirsiniz:")
    print("  python train_simclr.py")

