"""
SimCLR: A Simple Framework for Contrastive Learning of Visual Representations
Implementation based on: https://arxiv.org/abs/2002.05709
"""
import torch
import torch.nn as nn
import torchvision.models as models


class ProjectionHead(nn.Module):
    """Projection head for SimCLR"""
    def __init__(self, input_dim=512, hidden_dim=256, output_dim=64):
        super(ProjectionHead, self).__init__()
        self.layers = nn.Sequential(
            nn.Linear(input_dim, hidden_dim),
            nn.ReLU(),
            nn.Linear(hidden_dim, output_dim)
        )
    
    def forward(self, x):
        return self.layers(x)


class SimCLR(nn.Module):
    """SimCLR model with ResNet backbone"""
    def __init__(self, backbone='resnet18', embedding_dim=128, projection_dim=64):
        super(SimCLR, self).__init__()
        
        # Load backbone
        if backbone == 'resnet18':
            self.backbone = models.resnet18(pretrained=False)
            # Remove the final fully connected layer
            self.backbone = nn.Sequential(*list(self.backbone.children())[:-1])
            backbone_dim = 512
        elif backbone == 'resnet50':
            self.backbone = models.resnet50(pretrained=False)
            self.backbone = nn.Sequential(*list(self.backbone.children())[:-1])
            backbone_dim = 2048
        else:
            raise ValueError(f"Unsupported backbone: {backbone}")
        
        # Add a linear layer to get embedding_dim
        self.embedding = nn.Linear(backbone_dim, embedding_dim)
        
        # Projection head
        self.projection = ProjectionHead(
            input_dim=embedding_dim,
            hidden_dim=256,
            output_dim=projection_dim
        )
    
    def forward(self, x, return_embedding=False):
        # Extract features
        h = self.backbone(x)
        h = h.view(h.size(0), -1)  # Flatten
        z = self.embedding(h)
        
        if return_embedding:
            return z
        
        # Project to lower dimension
        p = self.projection(z)
        return p


def contrastive_loss(projections, temperature=0.07):
    """
    Compute contrastive loss (NT-Xent loss)
    
    Args:
        projections: Tensor of shape [2*N, projection_dim] where first N are views of first batch,
                     and next N are views of second batch
        temperature: Temperature parameter
    """
    device = projections.device
    batch_size = projections.shape[0] // 2
    
    # Normalize projections
    projections = nn.functional.normalize(projections, dim=1)
    
    # Split into two views
    z_i = projections[:batch_size]
    z_j = projections[batch_size:]
    
    # Compute similarity matrix
    # Each row i should be similar to row i+batch_size
    # We compute all pairwise similarities
    similarity_matrix = torch.matmul(projections, projections.T) / temperature
    
    # Create labels: positive pairs are (i, i+batch_size) and (i+batch_size, i)
    labels = torch.arange(batch_size, device=device)
    labels = torch.cat([labels + batch_size, labels])
    
    # Mask to remove self-similarity
    mask = torch.eye(2 * batch_size, device=device, dtype=torch.bool)
    similarity_matrix = similarity_matrix.masked_fill(mask, float('-inf'))
    
    # Compute cross-entropy loss
    loss = nn.functional.cross_entropy(similarity_matrix, labels)
    
    return loss

