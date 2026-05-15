#!/usr/bin/env python3
"""
Verification script to check if all requirements are met before running the UI
Run this before launching the Streamlit app
"""

import sys
import os
from pathlib import Path
import json

def check_environment():
    """Check if Python and virtual environment are properly set up"""
    print("=" * 60)
    print("ENVIRONMENT CHECK")
    print("=" * 60)
    
    # Python version
    py_version = f"{sys.version_info.major}.{sys.version_info.minor}"
    print(f"✓ Python Version: {py_version}")
    if sys.version_info < (3, 9):
        print(f"Warning: Python 3.9+ recommended, got {py_version}")
        return False
    
    # Check if in virtual environment
    in_venv = hasattr(sys, 'real_prefix') or (
        hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix
    )
    if in_venv:
        print(f"✓ Virtual Environment: Active ({sys.prefix})")
    else:
        print("✗ Virtual Environment: NOT ACTIVE")
        print("  Run: source .venv/bin/activate  (macOS/Linux)")
        print("  Or:  .venv\\Scripts\\activate     (Windows)")
        return False
    
    print()
    return True


def check_dependencies():
    """Check if required Python packages are installed"""
    print("=" * 60)
    print("DEPENDENCY CHECK")
    print("=" * 60)
    
    required_packages = {
        'torch': 'PyTorch',
        'torchvision': 'TorchVision',
        'PIL': 'Pillow',
        'numpy': 'NumPy',
        'streamlit': 'Streamlit',
        'matplotlib': 'Matplotlib',
        'yaml': 'PyYAML'
    }
    
    all_present = True
    for module, name in required_packages.items():
        try:
            __import__(module)
            print(f"✓ {name}")
        except ImportError:
            print(f"✗ {name} - MISSING")
            all_present = False
    
    if not all_present:
        print("\nInstall missing packages:")
        print("   pip install -q -r requirements.txt")
        print("   # or just the missing ones:")
        print("   pip install streamlit")
    
    print()
    return all_present


def check_model_files():
    """Check if model files exist"""
    print("=" * 60)
    print("MODEL FILES CHECK")
    print("=" * 60)
    
    models_dir = Path("models/final")
    required_models = ['baseline_best.pt', 'finetune_best.pt', 'improved_best.pt']
    
    all_exist = True
    if not models_dir.exists():
        print(f"✗ Directory not found: {models_dir}")
        return False
    
    for model_name in required_models:
        model_path = models_dir / model_name
        if model_path.exists():
            size_mb = model_path.stat().st_size / (1024 * 1024)
            print(f"✓ {model_name} ({size_mb:.1f} MB)")
        else:
            print(f"✗ {model_name} - MISSING")
            all_exist = False
    
    if not all_exist:
        print("\nSome models are missing!")
        print("   Expected models in: models/final/")
    
    print()
    return all_exist


def check_config_files():
    """Check if configuration files exist"""
    print("=" * 60)
    print("CONFIGURATION FILES CHECK")
    print("=" * 60)
    
    config_path = Path("configs/dataset_config.json")
    
    if not config_path.exists():
        print(f"✗ {config_path} - MISSING")
        return False
    
    try:
        with open(config_path) as f:
            config = json.load(f)
        
        print(f"✓ {config_path}")
        print(f"  - Classes: {config.get('num_classes', 'N/A')}")
        print(f"  - Input Size: {config.get('input_size', 'N/A')}")
        print(f"  - Class Names: {len(config.get('class_names', []))} classes")
    except json.JSONDecodeError:
        print(f"✗ {config_path} - INVALID JSON")
        return False
    
    print()
    return True


def check_app_files():
    """Check if application files exist"""
    print("=" * 60)
    print("APPLICATION FILES CHECK")
    print("=" * 60)
    
    required_files = ['app.py', 'model_utils.py', 'README_UI.md']
    all_exist = True
    
    for filename in required_files:
        filepath = Path(filename)
        if filepath.exists():
            size_kb = filepath.stat().st_size / 1024
            print(f"✓ {filename} ({size_kb:.1f} KB)")
        else:
            print(f"✗ {filename} - MISSING")
            all_exist = False
    
    print()
    return all_exist


def check_device():
    """Check available computing device"""
    print("=" * 60)
    print("DEVICE CHECK")
    print("=" * 60)
    
    try:
        import torch
        if torch.cuda.is_available():
            device_name = torch.cuda.get_device_name(0)
            device_mem = torch.cuda.get_device_properties(0).total_memory / 1e9
            print(f"✓ GPU: {device_name}")
            print(f"  Memory: {device_mem:.1f} GB")
        else:
            print("✓ GPU: Not available (will use CPU)")
            print("  Note: Inference will be slower on CPU")
    except Exception as e:
        print(f"Could not detect device: {e}")
    
    print()
    return True


def main():
    """Run all checks"""
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 58 + "║")
    print("║" + " RICE LEAF DISEASE DETECTION - VERIFICATION".center(58) + "║")
    print("║" + " " * 58 + "║")
    print("╚" + "=" * 58 + "╝")
    print("\n")
    
    checks = [
        ("Environment", check_environment),
        ("Dependencies", check_dependencies),
        ("Model Files", check_model_files),
        ("Configuration", check_config_files),
        ("Application Files", check_app_files),
        ("Device", check_device),
    ]
    
    results = {}
    for name, check_func in checks:
        try:
            results[name] = check_func()
        except Exception as e:
            print(f"✗ Error during {name} check: {e}\n")
            results[name] = False
    
    # Summary
    print("=" * 60)
    print("VERIFICATION SUMMARY")
    print("=" * 60)
    
    passed = sum(1 for v in results.values() if v)
    total = len(results)
    
    for name, passed_check in results.items():
        status = "✓ PASS" if passed_check else "✗ FAIL"
        print(f"{status:8} {name}")
    
    print()
    
    if all(results.values()):
        print("ALL CHECKS PASSED!")
        print("\nReady to launch the application:")
        print("   streamlit run app.py")
        print("\nFor detailed instructions, see: README_UI.md")
        return 0
    else:
        print(f"{total - passed}/{total} checks failed")
        print("\nPlease fix the issues above and try again")
        print("See README_UI.md for detailed troubleshooting")
        return 1


if __name__ == "__main__":
    sys.exit(main())
