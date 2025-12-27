"""
Model için web arayüzü - Gradio ile
"""
import os
import torch
import torch.nn as nn
from PIL import Image
import gradio as gr
from config import Config
from models.simclr import SimCLR
from data.augmentation import get_test_augmentation

# Model ve sınıflandırıcı yükleme
device = Config.DEVICE
model = None
classifier = None
class_names = []

def load_model():
    """Modeli yükle"""
    global model, classifier, class_names
    
    # SimCLR modelini yükle
    checkpoint_path = os.path.join(Config.CHECKPOINT_DIR, "simclr_final.pth")
    if not os.path.exists(checkpoint_path):
        return False, "Model bulunamadı! Önce eğitim yapın: python train_simclr.py"
    
    checkpoint = torch.load(checkpoint_path, map_location=device)
    model = SimCLR(
        backbone='resnet18',
        embedding_dim=checkpoint.get('embedding_dim', Config.EMBEDDING_DIM),
        projection_dim=checkpoint.get('projection_dim', Config.PROJECTION_DIM)
    ).to(device)
    model.load_state_dict(checkpoint['model_state_dict'])
    model.eval()
    
    # Backbone'u dondur
    for param in model.backbone.parameters():
        param.requires_grad = False
    for param in model.embedding.parameters():
        param.requires_grad = False
    
    # Sınıf isimlerini yükle
    from data.dataset import LabeledDataset
    labeled_dataset = LabeledDataset(Config.LABELED_DATA_DIR, transform=None)
    class_names = [labeled_dataset.idx_to_class[i] for i in range(len(labeled_dataset.idx_to_class))]
    num_classes = len(class_names)
    
    # Linear classifier'ı yükle (eğer varsa)
    classifier_path = os.path.join(Config.CHECKPOINT_DIR, "linear_classifier.pth")
    if os.path.exists(classifier_path):
        classifier = nn.Linear(Config.EMBEDDING_DIM, num_classes).to(device)
        classifier.load_state_dict(torch.load(classifier_path, map_location=device)['state_dict'])
        classifier.eval()
    else:
        # Eğer classifier yoksa, sadece embedding göster
        classifier = None
    
    return True, f"Model yüklendi! {num_classes} sınıf: {', '.join(class_names)}"

def predict_image(image):
    """Görüntüyü tahmin et"""
    global model, classifier, class_names
    
    if model is None:
        return "Model yüklenmedi! Önce 'Modeli Yükle' butonuna tıklayın."
    
    if image is None:
        return "Lütfen bir görüntü yükleyin."
    
    try:
        # Görüntüyü işle
        transform = get_test_augmentation(image_size=Config.IMAGE_SIZE)
        img_tensor = transform(image).unsqueeze(0).to(device)
        
        # Embedding çıkar
        with torch.no_grad():
            embedding = model(img_tensor, return_embedding=True)
        
        if classifier is not None:
            # Sınıflandırma yap
            logits = classifier(embedding)
            probs = torch.softmax(logits, dim=1)
            probs = probs.cpu().detach().numpy()[0]
            
            # Sonuçları formatla
            results = []
            for i, (class_name, prob) in enumerate(zip(class_names, probs)):
                results.append(f"{class_name}: {prob*100:.2f}%")
            
            # En yüksek tahmin
            pred_idx = probs.argmax()
            pred_class = class_names[pred_idx]
            pred_prob = probs[pred_idx] * 100
            
            result_text = f"**Tahmin: {pred_class}** ({pred_prob:.2f}%)\n\n"
            result_text += "Tüm sınıflar:\n"
            for r in results:
                result_text += f"- {r}\n"
            
            return result_text
        else:
            # Sadece embedding göster
            return f"Embedding boyutu: {embedding.shape[1]}\n\nLinear classifier eğitilmemiş. Önce 'python linear_probe.py' çalıştırın."
    
    except Exception as e:
        return f"Hata: {str(e)}"

# Gradio arayüzü
def create_interface():
    """Gradio arayüzü oluştur"""
    
    with gr.Blocks(title="Self-Supervised Learning - Kampüs Görüntü Sınıflandırıcı") as demo:
        gr.Markdown("""
        # 🏫 Kampüs Görüntü Sınıflandırıcı
        
        Self-supervised learning ile eğitilmiş model ile kampüs görüntülerini sınıflandırın.
        
        **Kullanım:**
        1. "Modeli Yükle" butonuna tıklayın
        2. Bir görüntü yükleyin (classroom, corridor, lab, cafeteria)
        3. "Tahmin Et" butonuna tıklayın
        """)
        
        with gr.Row():
            with gr.Column():
                load_btn = gr.Button("🔄 Modeli Yükle", variant="primary", size="lg")
                load_status = gr.Textbox(label="Durum", interactive=False)
            
        with gr.Row():
            with gr.Column():
                image_input = gr.Image(type="pil", label="Görüntü Yükle")
                predict_btn = gr.Button("🔍 Tahmin Et", variant="primary", size="lg")
            
            with gr.Column():
                output = gr.Markdown(label="Sonuçlar")
        
        # Örnek görüntüler
        gr.Markdown("### 📸 Örnek Görüntüler")
        example_images = []
        for class_name in ["classroom", "corridor", "lab", "cafeteria"]:
            class_dir = os.path.join(Config.LABELED_DATA_DIR, class_name)
            if os.path.exists(class_dir):
                images = [os.path.join(class_dir, f) for f in os.listdir(class_dir)[:2] 
                         if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
                example_images.extend(images)
        
        if example_images:
            gr.Examples(
                examples=[[img] for img in example_images[:8]],  # İlk 8 örnek
                inputs=image_input,
                label="Örnekler"
            )
        
        # Event handlers
        load_btn.click(fn=load_model, outputs=load_status)
        predict_btn.click(fn=predict_image, inputs=image_input, outputs=output)
        image_input.change(fn=predict_image, inputs=image_input, outputs=output)
    
    return demo

if __name__ == "__main__":
    # Modeli başlangıçta yükle
    success, message = load_model()
    print(message)
    
    # Arayüzü başlat
    demo = create_interface()
    
    # Port 7860 kullanılıyorsa otomatik olarak boş port bul
    import socket
    def find_free_port(start_port=7860):
        for port in range(start_port, start_port + 10):
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                if s.connect_ex(('127.0.0.1', port)) != 0:
                    return port
        return start_port  # Varsayılan
    
    port = find_free_port(7860)
    
    print(f"\n{'='*60}")
    print(f"Web arayuzu baslatiliyor...")
    print(f"Tarayicida acin: http://127.0.0.1:{port}")
    print(f"{'='*60}\n")
    
    demo.launch(server_name="127.0.0.1", server_port=port, share=False, theme=gr.themes.Soft())

