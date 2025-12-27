"""
Dataset classes for unlabeled and labeled data
"""
import os
import torch
from PIL import Image
from torch.utils.data import Dataset, DataLoader
from data.augmentation import get_simclr_augmentation, get_standard_augmentation, get_test_augmentation


class UnlabeledDataset(Dataset):
    """Dataset for unlabeled images (for self-supervised learning)"""
    def __init__(self, root_dir, transform=None):
        self.root_dir = root_dir
        self.transform = transform
        self.image_paths = []
        
        # Collect all image files
        if os.path.exists(root_dir):
            for file in os.listdir(root_dir):
                if file.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
                    self.image_paths.append(os.path.join(root_dir, file))
    
    def __len__(self):
        return len(self.image_paths)
    
    def __getitem__(self, idx):
        img_path = self.image_paths[idx]
        image = Image.open(img_path).convert('RGB')
        
        if self.transform:
            # Apply two different augmentations for contrastive learning
            view1 = self.transform(image)
            view2 = self.transform(image)
            return view1, view2
        
        return image


class LabeledDataset(Dataset):
    """Dataset for labeled images (for linear probing and baseline)"""
    def __init__(self, root_dir, transform=None, split='train'):
        self.root_dir = root_dir
        self.transform = transform
        self.images = []
        self.labels = []
        self.class_to_idx = {}
        self.idx_to_class = {}
        
        # Load images from class folders
        if os.path.exists(root_dir):
            classes = sorted([d for d in os.listdir(root_dir) 
                            if os.path.isdir(os.path.join(root_dir, d))])
            
            for idx, class_name in enumerate(classes):
                self.class_to_idx[class_name] = idx
                self.idx_to_class[idx] = class_name
                
                class_dir = os.path.join(root_dir, class_name)
                for file in os.listdir(class_dir):
                    if file.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
                        self.images.append(os.path.join(class_dir, file))
                        self.labels.append(idx)
    
    def __len__(self):
        return len(self.images)
    
    def __getitem__(self, idx):
        img_path = self.images[idx]
        label = self.labels[idx]
        
        try:
            image = Image.open(img_path).convert('RGB')
        except Exception as e:
            # Bozuk görüntü varsa, bir sonraki geçerli görüntüyü kullan
            print(f"Warning: Cannot load image {img_path}: {e}")
            # İlk geçerli görüntüyü kullan
            for i in range(len(self.images)):
                try:
                    alt_img_path = self.images[i]
                    image = Image.open(alt_img_path).convert('RGB')
                    label = self.labels[i]
                    break
                except:
                    continue

        if self.transform:
            image = self.transform(image)

        return image, label
    
    def get_num_classes(self):
        return len(self.class_to_idx)


def create_data_loaders(unlabeled_dir, labeled_dir, batch_size=32, image_size=224, 
                        num_workers=4, labeled_split_ratio=0.8):
    """
    Create data loaders for unlabeled and labeled data
    """
    # Unlabeled data loader (for self-supervised learning)
    unlabeled_loader = None
    if unlabeled_dir and os.path.exists(unlabeled_dir):
        unlabeled_transform = get_simclr_augmentation(image_size=image_size)
        unlabeled_dataset = UnlabeledDataset(unlabeled_dir, transform=unlabeled_transform)
        if len(unlabeled_dataset) > 0:
            unlabeled_loader = DataLoader(
                unlabeled_dataset, 
                batch_size=batch_size, 
                shuffle=True, 
                num_workers=num_workers,
                pin_memory=True
            )
    
    # Labeled data loaders (for evaluation)
    train_transform = get_standard_augmentation(image_size=image_size)
    test_transform = get_test_augmentation(image_size=image_size)
    
    # Create full dataset to get class mappings (without transform for now)
    full_dataset_no_transform = LabeledDataset(labeled_dir, transform=None)
    
    # Split into train and test indices
    train_size = int(labeled_split_ratio * len(full_dataset_no_transform))
    test_size = len(full_dataset_no_transform) - train_size
    indices = torch.randperm(len(full_dataset_no_transform)).tolist()
    train_indices = indices[:train_size]
    test_indices = indices[train_size:]
    
    # Create datasets with appropriate transforms
    class IndexedDataset(torch.utils.data.Dataset):
        def __init__(self, base_dataset, indices, transform):
            self.base_dataset = base_dataset
            self.indices = indices
            self.transform = transform
            self.class_to_idx = base_dataset.class_to_idx
            self.idx_to_class = base_dataset.idx_to_class
        
        def __len__(self):
            return len(self.indices)
        
        def __getitem__(self, idx):
            actual_idx = self.indices[idx]
            img, label = self.base_dataset[actual_idx]
            if self.transform:
                img = self.transform(img)
            return img, label
        
        def get_num_classes(self):
            return len(self.class_to_idx)
    
    train_dataset = IndexedDataset(full_dataset_no_transform, train_indices, train_transform)
    test_dataset = IndexedDataset(full_dataset_no_transform, test_indices, test_transform)
    
    # Create full dataset with transform for class info access
    full_dataset = LabeledDataset(labeled_dir, transform=train_transform)
    
    # Windows'ta multiprocessing sorunları için num_workers=0 kullan
    import sys
    if sys.platform == 'win32':
        num_workers = 0
    
    train_loader = DataLoader(
        train_dataset, 
        batch_size=batch_size, 
        shuffle=True, 
        num_workers=num_workers,
        pin_memory=False if num_workers == 0 else True
    )
    
    test_loader = DataLoader(
        test_dataset, 
        batch_size=batch_size, 
        shuffle=False, 
        num_workers=num_workers,
        pin_memory=False if num_workers == 0 else True
    )
    
    return unlabeled_loader, train_loader, test_loader, full_dataset

