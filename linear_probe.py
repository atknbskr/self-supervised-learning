"""
Linear probing: Freeze the backbone and train a simple classifier
"""
import os
import torch
import torch.nn as nn
from torch.optim import Adam
from torch.optim.lr_scheduler import StepLR
from tqdm import tqdm
import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import seaborn as sns

from config import Config
from models.simclr import SimCLR
from data.dataset import create_data_loaders


class LinearClassifier(nn.Module):
    """Simple linear classifier for probing"""
    def __init__(self, embedding_dim, num_classes):
        super(LinearClassifier, self).__init__()
        self.fc = nn.Linear(embedding_dim, num_classes)
    
    def forward(self, x):
        return self.fc(x)


def train_linear_probe(model, train_loader, test_loader, num_classes, 
                       num_epochs=50, learning_rate=0.001, device=None):
    """
    Train linear probe on frozen backbone
    
    Args:
        model: Pre-trained SimCLR model (backbone will be frozen)
        train_loader: Training data loader
        test_loader: Test data loader
        num_classes: Number of classes
        num_epochs: Number of training epochs
        learning_rate: Learning rate
        device: Device to use
    """
    if device is None:
        device = Config.DEVICE
    
    # Freeze backbone
    for param in model.backbone.parameters():
        param.requires_grad = False
    for param in model.embedding.parameters():
        param.requires_grad = False
    
    # Create linear classifier
    classifier = LinearClassifier(Config.EMBEDDING_DIM, num_classes).to(device)
    
    # Loss and optimizer
    criterion = nn.CrossEntropyLoss()
    optimizer = Adam(classifier.parameters(), lr=learning_rate)
    scheduler = StepLR(optimizer, step_size=15, gamma=0.1)
    
    # Training history
    train_losses = []
    train_accs = []
    test_accs = []
    
    print("Starting linear probing...")
    for epoch in range(num_epochs):
        # Training
        model.eval()
        classifier.train()
        train_loss = 0
        train_preds = []
        train_labels = []
        
        pbar = tqdm(train_loader, desc=f"Epoch {epoch+1}/{num_epochs} [Train]")
        for images, labels in pbar:
            images = images.to(device)
            labels = labels.to(device)
            
            # Get embeddings (no gradient for backbone)
            with torch.no_grad():
                embeddings = model(images, return_embedding=True)
            
            # Forward pass through classifier
            logits = classifier(embeddings)
            loss = criterion(logits, labels)
            
            # Backward pass
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
            
            train_loss += loss.item()
            preds = torch.argmax(logits, dim=1)
            train_preds.extend(preds.cpu().numpy())
            train_labels.extend(labels.cpu().numpy())
            
            pbar.set_postfix({'loss': loss.item()})
        
        scheduler.step()
        
        train_loss /= len(train_loader)
        train_acc = accuracy_score(train_labels, train_preds)
        train_losses.append(train_loss)
        train_accs.append(train_acc)
        
        # Testing
        model.eval()
        classifier.eval()
        test_preds = []
        test_labels = []
        
        with torch.no_grad():
            for images, labels in tqdm(test_loader, desc=f"Epoch {epoch+1}/{num_epochs} [Test]"):
                images = images.to(device)
                labels = labels.to(device)
                
                embeddings = model(images, return_embedding=True)
                logits = classifier(embeddings)
                preds = torch.argmax(logits, dim=1)
                
                test_preds.extend(preds.cpu().numpy())
                test_labels.extend(labels.cpu().numpy())
        
        test_acc = accuracy_score(test_labels, test_preds)
        test_accs.append(test_acc)
        
        print(f"Epoch {epoch+1}: Train Loss: {train_loss:.4f}, "
              f"Train Acc: {train_acc:.4f}, Test Acc: {test_acc:.4f}")
    
    # Final evaluation
    print("\nFinal Results:")
    print(f"Train Accuracy: {train_accs[-1]:.4f}")
    print(f"Test Accuracy: {test_accs[-1]:.4f}")
    
    # Classification report
    print("\nClassification Report:")
    print(classification_report(test_labels, test_preds))
    
    # Confusion matrix
    cm = confusion_matrix(test_labels, test_preds)
    plt.figure(figsize=(10, 8))
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
    plt.title('Confusion Matrix - Linear Probe')
    plt.ylabel('True Label')
    plt.xlabel('Predicted Label')
    os.makedirs(Config.RESULTS_DIR, exist_ok=True)
    plt.savefig(os.path.join(Config.RESULTS_DIR, 'linear_probe_confusion_matrix.png'))
    print(f"Confusion matrix saved to {Config.RESULTS_DIR}/linear_probe_confusion_matrix.png")
    
    # Plot training curves
    plt.figure(figsize=(12, 4))
    
    plt.subplot(1, 2, 1)
    plt.plot(train_losses)
    plt.xlabel('Epoch')
    plt.ylabel('Loss')
    plt.title('Training Loss')
    plt.grid(True)
    
    plt.subplot(1, 2, 2)
    plt.plot(train_accs, label='Train')
    plt.plot(test_accs, label='Test')
    plt.xlabel('Epoch')
    plt.ylabel('Accuracy')
    plt.title('Accuracy')
    plt.legend()
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig(os.path.join(Config.RESULTS_DIR, 'linear_probe_training_curves.png'))
    print(f"Training curves saved to {Config.RESULTS_DIR}/linear_probe_training_curves.png")
    
    # Save classifier for web interface
    classifier_path = os.path.join(Config.CHECKPOINT_DIR, "linear_classifier.pth")
    os.makedirs(Config.CHECKPOINT_DIR, exist_ok=True)
    # Sadece fc layer'ın state_dict'ini kaydet (app.py ile uyumlu olması için)
    torch.save({
        'state_dict': classifier.fc.state_dict(),  # fc layer'ın state_dict'i
        'num_classes': num_classes,
    }, classifier_path)
    print(f"Classifier saved to {classifier_path}")
    
    return {
        'train_acc': train_accs[-1],
        'test_acc': test_accs[-1],
        'train_accs': train_accs,
        'test_accs': test_accs
    }


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Linear probing with pre-trained SimCLR')
    parser.add_argument('--checkpoint', type=str, 
                        default=os.path.join(Config.CHECKPOINT_DIR, "simclr_final.pth"),
                        help='Path to SimCLR checkpoint')
    parser.add_argument('--labeled_data_dir', type=str, default=Config.LABELED_DATA_DIR,
                        help='Directory containing labeled images')
    parser.add_argument('--epochs', type=int, default=Config.LINEAR_PROBE_EPOCHS,
                        help='Number of training epochs')
    parser.add_argument('--lr', type=float, default=Config.LINEAR_PROBE_LR,
                        help='Learning rate')
    
    args = parser.parse_args()
    
    device = Config.DEVICE
    print(f"Using device: {device}")
    
    # Load pre-trained model
    print(f"Loading model from {args.checkpoint}")
    checkpoint = torch.load(args.checkpoint, map_location=device)
    model = SimCLR(
        backbone='resnet18',
        embedding_dim=checkpoint.get('embedding_dim', Config.EMBEDDING_DIM),
        projection_dim=checkpoint.get('projection_dim', Config.PROJECTION_DIM)
    ).to(device)
    model.load_state_dict(checkpoint['model_state_dict'])
    print("Model loaded successfully")
    
    # Create data loaders
    _, train_loader, test_loader, labeled_dataset = create_data_loaders(
        unlabeled_dir="",  # Not needed for linear probing
        labeled_dir=args.labeled_data_dir,
        batch_size=Config.BATCH_SIZE,
        image_size=Config.IMAGE_SIZE
    )
    
    num_classes = labeled_dataset.get_num_classes()
    print(f"Number of classes: {num_classes}")
    print(f"Train samples: {len(train_loader.dataset)}")
    print(f"Test samples: {len(test_loader.dataset)}")
    
    # Train linear probe
    results = train_linear_probe(
        model=model,
        train_loader=train_loader,
        test_loader=test_loader,
        num_classes=num_classes,
        num_epochs=args.epochs,
        learning_rate=args.lr,
        device=device
    )
    
    print(f"\nFinal Test Accuracy: {results['test_acc']:.4f}")

