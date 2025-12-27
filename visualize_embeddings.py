"""
Visualize embeddings using t-SNE or UMAP
"""
import os
import torch
import numpy as np
import matplotlib.pyplot as plt
from sklearn.manifold import TSNE
import umap
from tqdm import tqdm

from config import Config
from models.simclr import SimCLR
from data.dataset import LabeledDataset
from data.augmentation import get_test_augmentation
from torch.utils.data import DataLoader


def extract_embeddings(model, dataloader, device, max_samples=None):
    """Extract embeddings from the model"""
    model.eval()
    embeddings = []
    labels = []
    
    count = 0
    with torch.no_grad():
        for images, label_batch in tqdm(dataloader, desc="Extracting embeddings"):
            if max_samples and count >= max_samples:
                break
            
            images = images.to(device)
            emb = model(images, return_embedding=True)
            embeddings.append(emb.cpu().numpy())
            labels.extend(label_batch.numpy())
            count += len(label_batch)
            
            if max_samples and count >= max_samples:
                # Truncate if needed
                excess = count - max_samples
                if excess > 0:
                    embeddings[-1] = embeddings[-1][:-excess]
                    labels = labels[:-excess]
                break
    
    embeddings = np.concatenate(embeddings, axis=0)
    labels = np.array(labels)
    
    return embeddings, labels


def visualize_with_tsne(embeddings, labels, class_names, save_path):
    """Visualize embeddings using t-SNE"""
    print("Computing t-SNE...")
    tsne = TSNE(n_components=2, random_state=42, perplexity=min(30, len(embeddings)-1), max_iter=1000)
    embeddings_2d = tsne.fit_transform(embeddings)
    
    plt.figure(figsize=(12, 10))
    scatter = plt.scatter(embeddings_2d[:, 0], embeddings_2d[:, 1], 
                         c=labels, cmap='tab10', alpha=0.6, s=50)
    plt.colorbar(scatter)
    plt.title('t-SNE Visualization of Embeddings')
    plt.xlabel('t-SNE Dimension 1')
    plt.ylabel('t-SNE Dimension 2')
    
    # Add legend
    unique_labels = np.unique(labels)
    for label in unique_labels:
        mask = labels == label
        plt.scatter(embeddings_2d[mask, 0], embeddings_2d[mask, 1], 
                   label=class_names[label], alpha=0.6, s=50)
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"t-SNE visualization saved to {save_path}")


def visualize_with_umap(embeddings, labels, class_names, save_path):
    """Visualize embeddings using UMAP"""
    print("Computing UMAP...")
    reducer = umap.UMAP(n_components=2, random_state=42, n_neighbors=15, min_dist=0.1)
    embeddings_2d = reducer.fit_transform(embeddings)
    
    plt.figure(figsize=(12, 10))
    scatter = plt.scatter(embeddings_2d[:, 0], embeddings_2d[:, 1], 
                         c=labels, cmap='tab10', alpha=0.6, s=50)
    plt.colorbar(scatter)
    plt.title('UMAP Visualization of Embeddings')
    plt.xlabel('UMAP Dimension 1')
    plt.ylabel('UMAP Dimension 2')
    
    # Add legend
    unique_labels = np.unique(labels)
    for label in unique_labels:
        mask = labels == label
        plt.scatter(embeddings_2d[mask, 0], embeddings_2d[mask, 1], 
                   label=class_names[label], alpha=0.6, s=50)
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
    
    plt.tight_layout()
    plt.savefig(save_path, dpi=300, bbox_inches='tight')
    print(f"UMAP visualization saved to {save_path}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Visualize embeddings')
    parser.add_argument('--checkpoint', type=str, 
                        default=os.path.join(Config.CHECKPOINT_DIR, "simclr_final.pth"),
                        help='Path to SimCLR checkpoint')
    parser.add_argument('--labeled_data_dir', type=str, default=Config.LABELED_DATA_DIR,
                        help='Directory containing labeled images')
    parser.add_argument('--method', type=str, default='both',
                        choices=['tsne', 'umap', 'both'],
                        help='Visualization method')
    parser.add_argument('--max_samples', type=int, default=Config.NUM_SAMPLES_FOR_VIZ,
                        help='Maximum number of samples to visualize')
    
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
    
    # Create dataset
    transform = get_test_augmentation(image_size=Config.IMAGE_SIZE)
    dataset = LabeledDataset(args.labeled_data_dir, transform=transform)
    
    if len(dataset) == 0:
        print(f"Error: No images found in {args.labeled_data_dir}")
        exit(1)
    
    dataloader = DataLoader(
        dataset, 
        batch_size=Config.BATCH_SIZE, 
        shuffle=False, 
        num_workers=4
    )
    
    print(f"Found {len(dataset)} labeled images")
    
    # Get class names
    class_names = [dataset.idx_to_class[i] for i in range(len(dataset.idx_to_class))]
    print(f"Classes: {class_names}")
    
    # Extract embeddings
    embeddings, labels = extract_embeddings(
        model, dataloader, device, max_samples=args.max_samples
    )
    print(f"Extracted {len(embeddings)} embeddings of dimension {embeddings.shape[1]}")
    
    # Create results directory
    os.makedirs(Config.RESULTS_DIR, exist_ok=True)
    
    # Visualize
    if args.method in ['tsne', 'both']:
        tsne_path = os.path.join(Config.RESULTS_DIR, 'embeddings_tsne.png')
        visualize_with_tsne(embeddings, labels, class_names, tsne_path)
    
    if args.method in ['umap', 'both']:
        umap_path = os.path.join(Config.RESULTS_DIR, 'embeddings_umap.png')
        visualize_with_umap(embeddings, labels, class_names, umap_path)
    
    print("\nVisualization complete!")

