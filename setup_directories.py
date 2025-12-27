"""
Setup script to create necessary directories for the project
"""
import os
from config import Config

def setup_directories():
    """Create all necessary directories"""
    directories = [
        Config.UNLABELED_DATA_DIR,
        Config.LABELED_DATA_DIR,
        Config.CHECKPOINT_DIR,
        Config.RESULTS_DIR,
    ]
    
    print("Creating project directories...")
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f"  [OK] {directory}")
    
    # Create example class directories for labeled data
    example_classes = ['classroom', 'corridor', 'lab', 'cafeteria']
    for class_name in example_classes:
        class_dir = os.path.join(Config.LABELED_DATA_DIR, class_name)
        os.makedirs(class_dir, exist_ok=True)
        print(f"  [OK] {class_dir}")
    
    print("\n" + "="*60)
    print("Directory setup complete!")
    print("="*60)
    print("\nNext steps:")
    print(f"1. Add unlabeled campus images to: {Config.UNLABELED_DATA_DIR}")
    print(f"2. Add labeled images to class folders in: {Config.LABELED_DATA_DIR}")
    print("   - Each class should have its own folder (e.g., classroom/, corridor/, etc.)")
    print("3. Run the training scripts or use run_full_pipeline.py")
    print("\nExample structure:")
    print(f"  {Config.UNLABELED_DATA_DIR}/")
    print("    ├── img1.jpg")
    print("    ├── img2.jpg")
    print("    └── ...")
    print(f"  {Config.LABELED_DATA_DIR}/")
    print("    ├── classroom/")
    print("    │   ├── img1.jpg")
    print("    │   └── ...")
    print("    ├── corridor/")
    print("    │   ├── img1.jpg")
    print("    │   └── ...")
    print("    └── ...")

if __name__ == "__main__":
    setup_directories()

