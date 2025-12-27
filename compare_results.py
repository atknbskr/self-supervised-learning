"""
Compare results between self-supervised pretraining and baseline
"""
import os
import json
import matplotlib.pyplot as plt
import numpy as np

from config import Config


def compare_results(linear_probe_acc, baseline_acc, save_path=None):
    """
    Compare and visualize results
    
    Args:
        linear_probe_acc: Test accuracy from linear probing
        baseline_acc: Test accuracy from baseline training
        save_path: Path to save comparison plot
    """
    methods = ['Linear Probe\n(Self-Supervised)', 'Baseline\n(From Scratch)']
    accuracies = [linear_probe_acc, baseline_acc]
    colors = ['#2ecc71', '#e74c3c']
    
    # Create bar plot
    plt.figure(figsize=(10, 6))
    bars = plt.bar(methods, accuracies, color=colors, alpha=0.7, edgecolor='black', linewidth=2)
    
    # Add value labels on bars
    for bar, acc in zip(bars, accuracies):
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{acc:.4f}',
                ha='center', va='bottom', fontsize=14, fontweight='bold')
    
    plt.ylabel('Test Accuracy', fontsize=12)
    plt.title('Comparison: Self-Supervised Pretraining vs Training From Scratch', 
              fontsize=14, fontweight='bold')
    plt.ylim([0, 1.0])
    plt.grid(axis='y', alpha=0.3)
    
    # Calculate improvement
    improvement = linear_probe_acc - baseline_acc
    improvement_pct = (improvement / baseline_acc) * 100 if baseline_acc > 0 else 0
    
    # Add improvement text
    plt.text(0.5, 0.95, 
            f'Improvement: {improvement:.4f} ({improvement_pct:+.2f}%)',
            transform=plt.gca().transAxes,
            ha='center', fontsize=12, fontweight='bold',
            bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    
    if save_path:
        os.makedirs(os.path.dirname(save_path) if os.path.dirname(save_path) else '.', exist_ok=True)
        plt.savefig(save_path, dpi=300, bbox_inches='tight')
        print(f"Comparison plot saved to {save_path}")
    else:
        plt.savefig(os.path.join(Config.RESULTS_DIR, 'comparison.png'), 
                   dpi=300, bbox_inches='tight')
        print(f"Comparison plot saved to {Config.RESULTS_DIR}/comparison.png")
    
    # Print results
    print("\n" + "="*60)
    print("RESULTS COMPARISON")
    print("="*60)
    print(f"Linear Probe (Self-Supervised): {linear_probe_acc:.4f}")
    print(f"Baseline (From Scratch):       {baseline_acc:.4f}")
    print(f"Improvement:                    {improvement:.4f} ({improvement_pct:+.2f}%)")
    print("="*60)
    
    return improvement, improvement_pct


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description='Compare results')
    parser.add_argument('--linear_probe_acc', type=float, required=True,
                        help='Test accuracy from linear probing')
    parser.add_argument('--baseline_acc', type=float, required=True,
                        help='Test accuracy from baseline training')
    
    args = parser.parse_args()
    
    compare_results(args.linear_probe_acc, args.baseline_acc)

