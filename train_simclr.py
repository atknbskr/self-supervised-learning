"""
Train SimCLR model on unlabeled data
"""
import os
import torch
import torch.nn as nn
from torch.optim import Adam
from tqdm import tqdm
import matplotlib.pyplot as plt

from config import Config
from models.simclr import SimCLR, contrastive_loss
from data.dataset import UnlabeledDataset
from data.augmentation import get_simclr_augmentation
from torch.utils.data import DataLoader


def train_epoch(model, dataloader, optimizer, device, temperature):
    """Train for one epoch"""
    model.train()
    total_loss = 0
    num_batches = 0
    
    pbar = tqdm(dataloader, desc="Training")
    for view1, view2 in pbar:
        # Move to device
        view1 = view1.to(device)
        view2 = view2.to(device)
        
        # Concatenate views
        views = torch.cat([view1, view2], dim=0)
        
        # Forward pass
        projections = model(views)
        
        # Compute contrastive loss
        loss = contrastive_loss(projections, temperature=temperature)
        
        # Backward pass
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        
        total_loss += loss.item()
        num_batches += 1
        
        # Update progress bar
        pbar.set_postfix({'loss': loss.item()})
    
    return total_loss / num_batches


def train_simclr(unlabeled_data_dir, num_epochs=100, batch_size=32, 
                 learning_rate=0.0003, temperature=0.07, checkpoint_dir="checkpoints"):
    """
    Train SimCLR model
    
    Args:
        unlabeled_data_dir: Directory containing unlabeled images
        num_epochs: Number of training epochs
        batch_size: Batch size
        learning_rate: Learning rate
        temperature: Temperature parameter for contrastive loss
        checkpoint_dir: Directory to save checkpoints
    """
    device = Config.DEVICE
    print(f"Using device: {device}")
    
    # Create checkpoint directory
    os.makedirs(checkpoint_dir, exist_ok=True)
    
    # Create dataset and dataloader
    transform = get_simclr_augmentation(image_size=Config.IMAGE_SIZE, crop_size=Config.CROP_SIZE)
    dataset = UnlabeledDataset(unlabeled_data_dir, transform=transform)
    
    if len(dataset) == 0:
        print(f"Warning: No images found in {unlabeled_data_dir}")
        print("Please add images to the unlabeled data directory.")
        return None
    
    # Windows'ta multiprocessing sorunları için num_workers=0 kullan
    import sys
    num_workers = 0 if sys.platform == 'win32' else 4
    
    dataloader = DataLoader(
        dataset, 
        batch_size=batch_size, 
        shuffle=True, 
        num_workers=num_workers,
        pin_memory=False if num_workers == 0 else True
    )
    
    print(f"Found {len(dataset)} unlabeled images")
    
    # Create model
    model = SimCLR(
        backbone='resnet18',
        embedding_dim=Config.EMBEDDING_DIM,
        projection_dim=Config.PROJECTION_DIM
    ).to(device)
    
    # Optimizer
    optimizer = Adam(model.parameters(), lr=learning_rate, weight_decay=1e-4)
    
    # Training history
    train_losses = []
    
    print("Starting SimCLR training...")
    for epoch in range(num_epochs):
        print(f"\nEpoch {epoch+1}/{num_epochs}")
        loss = train_epoch(model, dataloader, optimizer, device, temperature)
        train_losses.append(loss)
        print(f"Average loss: {loss:.4f}")
        
        # Save checkpoint
        if (epoch + 1) % 10 == 0 or epoch == num_epochs - 1:
            checkpoint_path = os.path.join(checkpoint_dir, f"simclr_epoch_{epoch+1}.pth")
            torch.save({
                'epoch': epoch,
                'model_state_dict': model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict(),
                'loss': loss,
            }, checkpoint_path)
            print(f"Checkpoint saved: {checkpoint_path}")
    
    # Save final model
    final_model_path = os.path.join(checkpoint_dir, "simclr_final.pth")
    torch.save({
        'model_state_dict': model.state_dict(),
        'embedding_dim': Config.EMBEDDING_DIM,
        'projection_dim': Config.PROJECTION_DIM,
    }, final_model_path)
    print(f"\nFinal model saved: {final_model_path}")
    
    # Plot training curve
    plt.figure(figsize=(10, 6))
    plt.plot(train_losses)
    plt.xlabel('Epoch')
    plt.ylabel('Loss')
    plt.title('SimCLR Training Loss')
    plt.grid(True)
    os.makedirs(Config.RESULTS_DIR, exist_ok=True)
    plt.savefig(os.path.join(Config.RESULTS_DIR, 'simclr_training_loss.png'))
    print(f"Training curve saved to {Config.RESULTS_DIR}/simclr_training_loss.png")
    
    return model


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Train SimCLR model')
    parser.add_argument('--data_dir', type=str, default=Config.UNLABELED_DATA_DIR,
                        help='Directory containing unlabeled images')
    parser.add_argument('--epochs', type=int, default=Config.NUM_EPOCHS,
                        help='Number of training epochs')
    parser.add_argument('--batch_size', type=int, default=Config.BATCH_SIZE,
                        help='Batch size')
    parser.add_argument('--lr', type=float, default=Config.LEARNING_RATE,
                        help='Learning rate')
    
    args = parser.parse_args()
    
    train_simclr(
        unlabeled_data_dir=args.data_dir,
        num_epochs=args.epochs,
        batch_size=args.batch_size,
        learning_rate=args.lr,
        temperature=Config.TEMPERATURE,
        checkpoint_dir=Config.CHECKPOINT_DIR
    )

