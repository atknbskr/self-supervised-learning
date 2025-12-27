"""
Configuration file for self-supervised learning project
"""
import torch

class Config:
    # Data paths
    UNLABELED_DATA_DIR = "data/unlabeled"
    LABELED_DATA_DIR = "data/labeled"
    
    # Model parameters
    EMBEDDING_DIM = 128  # Dimension of the representation
    PROJECTION_DIM = 64  # Dimension of the projection head
    
    # Training parameters
    BATCH_SIZE = 32
    NUM_EPOCHS = 100
    LEARNING_RATE = 0.0003
    WEIGHT_DECAY = 1e-4
    TEMPERATURE = 0.07  # Temperature parameter for contrastive loss
    
    # Data augmentation
    IMAGE_SIZE = 224
    CROP_SIZE = 224
    
    # Linear probing
    LINEAR_PROBE_EPOCHS = 50
    LINEAR_PROBE_LR = 0.001
    
    # Baseline training
    BASELINE_EPOCHS = 50
    BASELINE_LR = 0.001
    
    # Device
    DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    
    # Paths
    CHECKPOINT_DIR = "checkpoints"
    RESULTS_DIR = "results"
    
    # Visualization
    NUM_SAMPLES_FOR_VIZ = 500  # Number of samples for t-SNE/UMAP visualization

