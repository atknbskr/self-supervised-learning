"""
Strong data augmentation for self-supervised learning
Includes: random crops, flips, color jitter, blur, etc.
"""
import torch
import torchvision.transforms as transforms
from torchvision.transforms import functional as F
import random


class GaussianBlur:
    """Gaussian blur augmentation"""
    def __init__(self, kernel_size=23, sigma=(0.1, 2.0)):
        self.kernel_size = kernel_size
        self.sigma = sigma
    
    def __call__(self, img):
        sigma = random.uniform(self.sigma[0], self.sigma[1])
        return F.gaussian_blur(img, self.kernel_size, [sigma, sigma])


def get_simclr_augmentation(image_size=224, crop_size=224):
    """
    Get augmentation pipeline for SimCLR training
    Returns two different augmentation transforms
    """
    augmentation = transforms.Compose([
        transforms.RandomResizedCrop(crop_size, scale=(0.2, 1.0)),
        transforms.RandomHorizontalFlip(p=0.5),
        transforms.RandomApply([
            transforms.ColorJitter(brightness=0.4, contrast=0.4, saturation=0.4, hue=0.1)
        ], p=0.8),
        transforms.RandomGrayscale(p=0.2),
        transforms.RandomApply([GaussianBlur()], p=0.5),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
    ])
    
    return augmentation


def get_standard_augmentation(image_size=224):
    """Standard augmentation for supervised training"""
    return transforms.Compose([
        transforms.Resize((image_size, image_size)),
        transforms.RandomHorizontalFlip(p=0.5),
        transforms.RandomApply([
            transforms.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.2, hue=0.1)
        ], p=0.5),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
    ])


def get_test_augmentation(image_size=224):
    """Augmentation for testing/validation"""
    return transforms.Compose([
        transforms.Resize((image_size, image_size)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
    ])
