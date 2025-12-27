"""
Full pipeline script to run all experiments
This script runs:
1. SimCLR training on unlabeled data
2. Linear probing evaluation
3. Baseline training from scratch
4. Embedding visualization
5. Results comparison
"""
import os
import sys
import subprocess
from config import Config

def run_command(cmd, description):
    """Run a command and handle errors"""
    print(f"\n{'='*60}")
    print(f"Running: {description}")
    print(f"{'='*60}")
    print(f"Command: {cmd}")
    print()
    
    result = subprocess.run(cmd, shell=True)
    if result.returncode != 0:
        print(f"Error running: {description}")
        return False
    return True

def main():
    print("="*60)
    print("Self-Supervised Learning - Full Pipeline")
    print("="*60)
    
    # Check if data directories exist
    if not os.path.exists(Config.UNLABELED_DATA_DIR):
        print(f"Error: Unlabeled data directory not found: {Config.UNLABELED_DATA_DIR}")
        print("Please create the directory and add unlabeled images.")
        return
    
    if not os.path.exists(Config.LABELED_DATA_DIR):
        print(f"Error: Labeled data directory not found: {Config.LABELED_DATA_DIR}")
        print("Please create the directory with class subdirectories.")
        return
    
    # Create necessary directories
    os.makedirs(Config.CHECKPOINT_DIR, exist_ok=True)
    os.makedirs(Config.RESULTS_DIR, exist_ok=True)
    
    # Step 1: Train SimCLR
    print("\nStep 1: Training SimCLR on unlabeled data...")
    cmd = f"python train_simclr.py --data_dir {Config.UNLABELED_DATA_DIR} --epochs {Config.NUM_EPOCHS} --batch_size {Config.BATCH_SIZE}"
    if not run_command(cmd, "SimCLR Training"):
        print("SimCLR training failed. Exiting.")
        return
    
    # Step 2: Linear Probing
    print("\nStep 2: Linear probing with pre-trained SimCLR...")
    checkpoint_path = os.path.join(Config.CHECKPOINT_DIR, "simclr_final.pth")
    cmd = f"python linear_probe.py --checkpoint {checkpoint_path} --labeled_data_dir {Config.LABELED_DATA_DIR} --epochs {Config.LINEAR_PROBE_EPOCHS}"
    if not run_command(cmd, "Linear Probing"):
        print("Linear probing failed. Continuing with other steps...")
    
    # Step 3: Baseline Training
    print("\nStep 3: Training baseline model from scratch...")
    cmd = f"python train_baseline.py --labeled_data_dir {Config.LABELED_DATA_DIR} --epochs {Config.BASELINE_EPOCHS}"
    if not run_command(cmd, "Baseline Training"):
        print("Baseline training failed. Continuing with visualization...")
    
    # Step 4: Embedding Visualization
    print("\nStep 4: Visualizing embeddings...")
    cmd = f"python visualize_embeddings.py --checkpoint {checkpoint_path} --labeled_data_dir {Config.LABELED_DATA_DIR} --method both"
    if not run_command(cmd, "Embedding Visualization"):
        print("Visualization failed. Continuing...")
    
    print("\n" + "="*60)
    print("Pipeline completed!")
    print("="*60)
    print(f"\nResults are saved in: {Config.RESULTS_DIR}")
    print(f"Checkpoints are saved in: {Config.CHECKPOINT_DIR}")
    print("\nTo compare results, you can manually run:")
    print("python compare_results.py --linear_probe_acc <acc> --baseline_acc <acc>")
    print("\nOr check the individual result files in the results directory.")

if __name__ == "__main__":
    main()

