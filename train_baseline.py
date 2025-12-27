"""
Train baseline model from scratch on labeled data only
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
import torchvision.models as models
from data.dataset import create_data_loaders


def create_baseline_model(num_classes, backbone='resnet18'):
    """Create a baseline model (ResNet) for classification"""
    if backbone == 'resnet18':
        model = models.resnet18(pretrained=False)
        model.fc = nn.Linear(model.fc.in_features, num_classes)
    elif backbone == 'resnet50':
        model = models.resnet50(pretrained=False)
        model.fc = nn.Linear(model.fc.in_features, num_classes)
    else:
        raise ValueError(f"Unsupported backbone: {backbone}")
    
    return model


def train_baseline(model, train_loader, test_loader, num_classes,
                   num_epochs=50, learning_rate=0.001, device=None):
    """
    Train baseline model from scratch
    
    Args:
        model: Model to train
        train_loader: Training data loader
        test_loader: Test data loader
        num_classes: Number of classes
        num_epochs: Number of training epochs
        learning_rate: Learning rate
        device: Device to use
    """
    if device is None:
        device = Config.DEVICE
    
    model = model.to(device)
    
    # Loss and optimizer
    criterion = nn.CrossEntropyLoss()
    optimizer = Adam(model.parameters(), lr=learning_rate, weight_decay=1e-4)
    scheduler = StepLR(optimizer, step_size=15, gamma=0.1)
    
    # Training history
    train_losses = []
    train_accs = []
    test_accs = []
    
    print("Starting baseline training (from scratch)...")
    for epoch in range(num_epochs):
        # Training
        model.train()
        train_loss = 0
        train_preds = []
        train_labels = []
        
        pbar = tqdm(train_loader, desc=f"Epoch {epoch+1}/{num_epochs} [Train]")
        for images, labels in pbar:
            images = images.to(device)
            labels = labels.to(device)
            
            # Forward pass
            logits = model(images)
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
        test_preds = []
        test_labels = []
        
        with torch.no_grad():
            for images, labels in tqdm(test_loader, desc=f"Epoch {epoch+1}/{num_epochs} [Test]"):
                images = images.to(device)
                labels = labels.to(device)
                
                logits = model(images)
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
    plt.title('Confusion Matrix - Baseline (From Scratch)')
    plt.ylabel('True Label')
    plt.xlabel('Predicted Label')
    os.makedirs(Config.RESULTS_DIR, exist_ok=True)
    plt.savefig(os.path.join(Config.RESULTS_DIR, 'baseline_confusion_matrix.png'))
    print(f"Confusion matrix saved to {Config.RESULTS_DIR}/baseline_confusion_matrix.png")
    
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
    plt.savefig(os.path.join(Config.RESULTS_DIR, 'baseline_training_curves.png'))
    print(f"Training curves saved to {Config.RESULTS_DIR}/baseline_training_curves.png")
    
    # Save model
    model_path = os.path.join(Config.CHECKPOINT_DIR, "baseline_final.pth")
    torch.save({
        'model_state_dict': model.state_dict(),
        'num_classes': num_classes,
    }, model_path)
    print(f"Model saved to {model_path}")
    
    return {
        'train_acc': train_accs[-1],
        'test_acc': test_accs[-1],
        'train_accs': train_accs,
        'test_accs': test_accs
    }


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Train baseline model from scratch')
    parser.add_argument('--labeled_data_dir', type=str, default=Config.LABELED_DATA_DIR,
                        help='Directory containing labeled images')
    parser.add_argument('--epochs', type=int, default=Config.BASELINE_EPOCHS,
                        help='Number of training epochs')
    parser.add_argument('--lr', type=float, default=Config.BASELINE_LR,
                        help='Learning rate')
    parser.add_argument('--backbone', type=str, default='resnet18',
                        choices=['resnet18', 'resnet50'],
                        help='Backbone architecture')
    
    args = parser.parse_args()
    
    device = Config.DEVICE
    print(f"Using device: {device}")
    
    # Create data loaders
    _, train_loader, test_loader, labeled_dataset = create_data_loaders(
        unlabeled_dir="",  # Not needed for baseline
        labeled_dir=args.labeled_data_dir,
        batch_size=Config.BATCH_SIZE,
        image_size=Config.IMAGE_SIZE
    )
    
    num_classes = labeled_dataset.get_num_classes()
    print(f"Number of classes: {num_classes}")
    print(f"Train samples: {len(train_loader.dataset)}")
    print(f"Test samples: {len(test_loader.dataset)}")
    
    # Create model
    model = create_baseline_model(num_classes, backbone=args.backbone)
    print(f"Created {args.backbone} model with {num_classes} classes")
    
    # Train baseline
    results = train_baseline(
        model=model,
        train_loader=train_loader,
        test_loader=test_loader,
        num_classes=num_classes,
        num_epochs=args.epochs,
        learning_rate=args.lr,
        device=device
    )
    
    print(f"\nFinal Test Accuracy: {results['test_acc']:.4f}")

