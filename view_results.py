"""
Model sonuçlarını görüntüleme ve değerlendirme scripti
"""
import os
import matplotlib.pyplot as plt
from PIL import Image
import glob

def show_training_results():
    """Eğitim sonuçlarını göster"""
    results_dir = "results"
    
    print("="*60)
    print("MODEL SONUÇLARI VE GÖRSELLEŞTİRMELER")
    print("="*60)
    
    # Training loss
    loss_path = os.path.join(results_dir, "simclr_training_loss.png")
    if os.path.exists(loss_path):
        print(f"\n1. SimCLR Eğitim Loss Grafiği:")
        print(f"   {loss_path}")
        img = Image.open(loss_path)
        img.show()
    else:
        print("\n1. SimCLR Training Loss: Bulunamadı")
    
    # Linear probe results
    linear_probe_curves = os.path.join(results_dir, "linear_probe_training_curves.png")
    linear_probe_cm = os.path.join(results_dir, "linear_probe_confusion_matrix.png")
    
    if os.path.exists(linear_probe_curves):
        print(f"\n2. Linear Probing Eğitim Eğrileri:")
        print(f"   {linear_probe_curves}")
        img = Image.open(linear_probe_curves)
        img.show()
    
    if os.path.exists(linear_probe_cm):
        print(f"\n3. Linear Probing Confusion Matrix:")
        print(f"   {linear_probe_cm}")
        img = Image.open(linear_probe_cm)
        img.show()
    
    # Baseline results
    baseline_curves = os.path.join(results_dir, "baseline_training_curves.png")
    baseline_cm = os.path.join(results_dir, "baseline_confusion_matrix.png")
    
    if os.path.exists(baseline_curves):
        print(f"\n4. Baseline Eğitim Eğrileri:")
        print(f"   {baseline_curves}")
        img = Image.open(baseline_curves)
        img.show()
    
    if os.path.exists(baseline_cm):
        print(f"\n5. Baseline Confusion Matrix:")
        print(f"   {baseline_cm}")
        img = Image.open(baseline_cm)
        img.show()
    
    # Embedding visualizations
    tsne_path = os.path.join(results_dir, "embeddings_tsne.png")
    umap_path = os.path.join(results_dir, "embeddings_umap.png")
    
    if os.path.exists(tsne_path):
        print(f"\n6. t-SNE Embedding Görselleştirmesi:")
        print(f"   {tsne_path}")
        img = Image.open(tsne_path)
        img.show()
    
    if os.path.exists(umap_path):
        print(f"\n7. UMAP Embedding Görselleştirmesi:")
        print(f"   {umap_path}")
        img = Image.open(umap_path)
        img.show()
    
    # Comparison
    comparison_path = os.path.join(results_dir, "comparison.png")
    if os.path.exists(comparison_path):
        print(f"\n8. Sonuç Karşılaştırması:")
        print(f"   {comparison_path}")
        img = Image.open(comparison_path)
        img.show()
    
    print("\n" + "="*60)
    print("Tüm görseller açıldı!")
    print("="*60)
    print("\nNot: Eğer görseller açılmadıysa, results/ klasöründeki")
    print("PNG dosyalarını manuel olarak açabilirsiniz.")


if __name__ == "__main__":
    show_training_results()

