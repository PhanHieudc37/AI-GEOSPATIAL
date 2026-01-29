"""
Setup Checker Script
Kiểm tra môi trường và dependencies trước khi chạy pipeline
"""
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check Python version"""
    print("Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"Python {version.major}.{version.minor}.{version.micro} OK")
        return True
    else:
        print(f"Python {version.major}.{version.minor}.{version.micro} - Need Python 3.8+")
        return False

def check_cuda():
    """Check CUDA availability"""
    print("\nChecking CUDA...")
    try:
        import torch
        if torch.cuda.is_available():
            print(f"✓ CUDA available")
            print(f"  GPU: {torch.cuda.get_device_name(0)}")
            print(f"  CUDA Version: {torch.version.cuda}")
            return True
        else:
            print(" CUDA not available - will use CPU (slower)")
            return False
    except ImportError:
        print(" PyTorch not installed yet")
        return False

def check_packages():
    """Check required packages"""
    print("\nChecking packages...")
    packages = {
        'numpy': 'numpy',
        'opencv-python': 'cv2',
        'rasterio': 'rasterio',
        'shapely': 'shapely',
        'pyproj': 'pyproj',
        'ultralytics': 'ultralytics',
        'loguru': 'loguru',
        'pyyaml': 'yaml',
        'tqdm': 'tqdm'
    }
    
    missing = []
    for package_name, import_name in packages.items():
        try:
            __import__(import_name)
            print(f" {package_name}")
        except ImportError:
            print(f" {package_name} - NOT INSTALLED")
            missing.append(package_name)
    
    return len(missing) == 0, missing

def check_files():
    """Check required files"""
    print("\nChecking files...")
    
    checks = {
        'Config file': Path('config/config.yaml'),
        'Main script': Path('main.py'),
        'Data directory': Path('../data test'),
        'Weights directory': Path('weights')
    }
    
    all_ok = True
    for name, path in checks.items():
        if path.exists():
            print(f" {name}: {path}")
        else:
            print(f" {name}: {path} - NOT FOUND")
            all_ok = False
    
    # Check data files
    data_dir = Path('../data test')
    if data_dir.exists():
        tif_files = list(data_dir.glob('*.tif'))
        print(f"  Found {len(tif_files)} .tif files")
        for f in tif_files:
            print(f"    - {f.name}")
    
    return all_ok

def check_model_weights():
    """Check model weights"""
    print("\nChecking model weights...")
    weights_path = Path('weights/best.pt')
    
    if weights_path.exists():
        size_mb = weights_path.stat().st_size / 1024 / 1024
        print(f" Model weights found: {weights_path} ({size_mb:.1f} MB)")
        return True
    else:
        print(f" Model weights not found: {weights_path}")
        print("  You need to:")
        print("  1. Train a YOLOv11-OBB model, OR")
        print("  2. Download pretrained weights, OR")
        print("  3. Use YOLOv11n-OBB default weights")
        return False

def suggest_next_steps(issues):
    """Suggest next steps based on issues found"""
    print("\n" + "="*60)
    print("NEXT STEPS:")
    print("="*60)
    
    if 'packages' in issues:
        print("\n1. Install dependencies:")
        print("   pip install -r requirements.txt")
        
    if 'model' in issues:
        print("\n2. Get model weights:")
        print("   Option A: Download YOLOv8n-OBB pretrained (for quick testing)")
        print("   wget https://github.com/ultralytics/assets/releases/download/v8.2.0/yolov8n-obb.pt")
        print("   mv yolov8n-obb.pt weights/best.pt")
        print("")
        print("   Option B: Use provided script to download")
        print("   python scripts/download_weights.py")
        print("")
        print("   Option C: Train YOLOv11-OBB on DOTA dataset (recommended)")
        print("   python scripts/train_baseline.py")
        print("   python scripts/train_improved.py")
        
    if 'files' in issues:
        print("\n3. Create missing directories:")
        print("   mkdir -p weights output logs checkpoints")
        
    if len(issues) == 0:
        print("\n✓ All checks passed!")
        print("\nYou can now run the pipeline:")
        print("  python main.py --input '../data test/AOI_01.tif' --output output/result.geojson")

def main():
    """Main check function"""
    print("="*60)
    print("SHIP DETECTION PIPELINE - SETUP CHECKER")
    print("="*60)
    
    issues = []
    
    # Check Python
    if not check_python_version():
        issues.append('python')
    
    # Check CUDA
    check_cuda()  # Optional, not an issue if missing
    
    # Check packages
    packages_ok, missing = check_packages()
    if not packages_ok:
        issues.append('packages')
    
    # Check files
    if not check_files():
        issues.append('files')
    
    # Check model
    if not check_model_weights():
        issues.append('model')
    
    # Suggest next steps
    suggest_next_steps(issues)
    
    return len(issues) == 0

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)
