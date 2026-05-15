# 📋 SETUP INSTRUCTIONS - Rice Leaf Disease Detection UI

Created files have been added to your project. This document summarizes everything.

## 📦 What's New

### Files Created:

1. **`app.py`** (450+ lines)
   - Main Streamlit web application
   - Model selection interface
   - Image upload and display
   - Real-time predictions with technical details
   - Probability distribution visualization
   - Top-5 predictions ranking

2. **`model_utils.py`** (200+ lines)
   - Reusable model loading utilities
   - Image preprocessing functions
   - Inference engine
   - Can be used in other scripts/applications

3. **`README_UI.md`** (500+ lines)
   - Comprehensive documentation
   - Installation instructions
   - Usage guide with screenshots
   - Technical details
   - Troubleshooting section
   - Disease classes explanation

4. **`QUICK_START.md`** (200+ lines)
   - 30-second quick start guide
   - Troubleshooting table
   - Disease class reference
   - Model comparison guide

5. **`verify_setup.py`** (Python script)
   - Automated setup verification
   - Checks all dependencies
   - Verifies model files exist
   - Tests configuration files
   - Detects GPU/CUDA availability

6. **`example_usage.py`** (Python script)
   - 5 different usage examples
   - Programmatic API reference
   - Shows how to use models in other scripts
   - Complete workflow demonstration

7. **`run_ui.sh`** (Shell script - macOS/Linux)
   - One-command launcher
   - Automatically activates .venv
   - Runs setup verification
   - Launches Streamlit app

8. **`run_ui.bat`** (Batch script - Windows)
   - Windows version of launcher
   - Automatically activates .venv
   - Runs setup verification
   - Launches Streamlit app

---

## 🚀 Quick Launch (Choose Your OS)

### macOS/Linux - Option A (Recommended):
```bash
./run_ui.sh
```

### macOS/Linux - Option B (Manual):
```bash
source .venv/bin/activate
pip install -q streamlit
python verify_setup.py
streamlit run app.py
```

### Windows - Option A (Recommended):
```bash
run_ui.bat
```

### Windows - Option B (Manual):
```bash
.venv\Scripts\activate
pip install -q streamlit
python verify_setup.py
streamlit run app.py
```

---

## ✅ Pre-Launch Requirements

1. **Virtual Environment**
   - You mentioned `.venv` already exists ✅
   - It will be automatically activated by launch scripts

2. **Dependencies**
   - All are in `requirements.txt` ✅
   - Run: `pip install -q -r requirements.txt`

3. **Models**
   - Must exist in `models/final/`
   - Expected: `baseline_best.pt`, `finetune_best.pt`, `improved_best.pt`
   - Verify: `ls models/final/`

4. **Configuration**
   - `configs/dataset_config.json` must exist ✅
   - Used by app for class names and normalization

---

## 🎯 What to Do Now

### Step 1: Install Streamlit
```bash
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -q streamlit
```

### Step 2: Verify Setup
```bash
python verify_setup.py
```

Expected output:
```
✓ Python Version: 3.9+
✓ Virtual Environment: Active
✓ Dependencies: All installed
✓ Model Files: All found
✓ Configuration: Valid
✓ Device: GPU detected (or CPU)

✅ ALL CHECKS PASSED!
🚀 Ready to launch: streamlit run app.py
```

### Step 3: Launch Application
```bash
streamlit run app.py
```

Browser opens automatically to `http://localhost:8501`

---

## 📖 Documentation Files

| File | Purpose | Read Time |
|------|---------|-----------|
| `QUICK_START.md` | 30-second overview | 2 min |
| `README_UI.md` | Complete guide | 15 min |
| `app.py` | Source code | 20 min |
| `model_utils.py` | Utilities source | 10 min |
| `example_usage.py` | Code examples | 10 min |

---

## 🎨 User Interface Overview

### Left Sidebar:
- **Model Selection**: Dropdown to choose which model
- **Configuration Info**: Device type, classes, input size
- **Status**: Confirmation messages

### Main Area (Left Column):
- **Image Upload**: File chooser for JPG/PNG/JPEG
- **Image Display**: Shows uploaded photo
- **Image Info**: Format, size, upload time

### Main Area (Right Column):
- **Predicted Class**: Large, prominent display
- **Confidence Score**: Percentage (0-100%)
- **Raw Logits**: Neural network outputs (expandable)
- **Probability Distribution**: Bar chart and table (expanded)
- **Top-5 Predictions**: Ranked predictions (expanded)
- **Technical Info**: Metadata about model (expandable)

---

## 🔍 Features Explained

### Model Selection
- **baseline_best.pt**: Original trained model
- **finetune_best.pt**: Fine-tuned with adjusted learning rates
- **improved_best.pt**: Enhanced with architectural improvements
- **Compare**: Load same image with different models to compare

### Prediction Display
- **Raw Logits**: Pre-softmax outputs from neural network
- **Probabilities**: Post-softmax values (sum to 1.0)
- **Confidence**: Max probability for predicted class
- **Top-5**: Shows diversity in model's predictions

### Technical Details
- **Normalization**: ImageNet standard (Mean/Std shown)
- **Architecture**: MobileNetV2 (mobile-optimized CNN)
- **Device**: GPU or CPU (shown in sidebar)
- **Preprocessing**: Automatic resizing to 224×224

---

## 🛠️ For Developers

### Using Models Programmatically

```python
from model_utils import load_model_by_name
from PIL import Image

# Load model
model = load_model_by_name("improved_best")

# Predict
image = Image.open("rice_leaf.jpg")
results = model.predict(image)

# Access results
print(results['predicted_class'])      # str
print(results['confidence'])           # float 0-1
print(results['all_probabilities'])    # numpy array
print(results['raw_logits'])           # numpy array
```

See `example_usage.py` for 5 complete examples.

### Extending the UI

To add more models:
1. Train model and save to `models/final/model_name.pt`
2. App automatically detects it on next launch
3. Appears in model selection dropdown

To modify UI:
- Edit `app.py` directly
- Streamlit will hot-reload on save
- See `README_UI.md` for Streamlit documentation links

---

## ⚠️ Common Issues

### Issue: Module not found errors
```bash
source .venv/bin/activate
pip install -q -r requirements.txt
```

### Issue: GPU not detected
```bash
# Check CUDA:
python -c "import torch; print(torch.cuda.is_available())"

# If False, app will automatically use CPU
# Inference will be slower but still work
```

### Issue: App runs slow on first run
- Streamlit caches models after first run
- Refresh browser to use cached version
- Subsequent runs will be faster

### Issue: Image upload fails
- Ensure file is JPG, PNG, or JPEG
- Verify file is not corrupted
- Try uploading a different image
- Check browser's file upload permissions

### More Issues?
Run `python verify_setup.py` to diagnose

---

## 📊 Disease Classes (Quick Reference)

| Class | Symptoms |
|-------|----------|
| Bacterial Leaf Blight | Yellow/brown stripes with lesions |
| Brown Spot | Oval/circular brown spots |
| Healthy | No visible symptoms |
| Hispa | White feeding scars, stripes |
| Leaf Blast | Diamond-shaped gray lesions |
| Leaf Scald | Longitudinal stripes along leaf |
| Leaf Smut | Black powdery coating |
| Narrow Brown Leaf Spot | Thin brown linear lesions |
| Neck Blast | Lesions at leaf neck |

---

## 💡 Tips for Best Results

1. **Image Quality**
   - Use natural daylight
   - Focus on affected areas
   - Show both healthy and diseased portions
   - Minimize background clutter

2. **Model Selection**
   - Compare all 3 models for consensus
   - If 2+ agree → Very high confidence
   - If they disagree → Consider image quality

3. **Interpretation**
   - Confidence > 90% → Reliable
   - Confidence 70-90% → Verify
   - Confidence < 70% → Review manually

4. **Performance**
   - GPU makes inference 10x faster
   - CPU works but slower
   - Models are cached after first load

---

## 🔄 Workflow Example

1. **Activate Environment**
   ```bash
   source .venv/bin/activate
   ```

2. **Verify Setup** (optional but recommended)
   ```bash
   python verify_setup.py
   ```

3. **Launch App**
   ```bash
   streamlit run app.py
   ```

4. **In Browser**
   - Select model from dropdown
   - Upload rice leaf image
   - View predictions and confidence
   - Compare with other models if desired
   - Interpret results

5. **Stop App**
   - Press `Ctrl+C` in terminal
   - Close browser tab

6. **Deactivate Environment** (optional)
   ```bash
   deactivate
   ```

---

## 📞 Support

### Documentation Files (Read These First):
1. `QUICK_START.md` - Quick reference
2. `README_UI.md` - Complete guide
3. `example_usage.py` - Code examples

### Troubleshooting:
- Run `python verify_setup.py` to diagnose issues
- Check `README_UI.md` troubleshooting section
- Verify project structure matches documentation

### Running Verification:
```bash
python verify_setup.py
```

This will check:
- ✓ Python version
- ✓ Virtual environment
- ✓ Dependencies installed
- ✓ Model files exist
- ✓ Configuration valid
- ✓ GPU/CUDA availability

---

## 🎓 Learning Resources

- **Streamlit Docs**: https://docs.streamlit.io/
- **PyTorch Docs**: https://pytorch.org/docs/
- **MobileNetV2**: https://arxiv.org/abs/1801.04381

---

## ✨ Features Summary

✅ Multi-model selection  
✅ Image upload with preview  
✅ Real-time predictions  
✅ Confidence scores (%)  
✅ Probability distribution visualization  
✅ Top-5 predictions  
✅ Raw logits display  
✅ Automatic GPU detection  
✅ Mobile-optimized design  
✅ Responsive layout  

---

## 🚀 You're Ready!

Everything is set up. Just run:

### macOS/Linux:
```bash
./run_ui.sh
# or
source .venv/bin/activate && streamlit run app.py
```

### Windows:
```bash
run_ui.bat
# or
.venv\Scripts\activate && streamlit run app.py
```

**The browser will open automatically. Happy disease detection! 🌾🔍**

---

**Created:** May 19, 2026  
**Project:** Rice Leaf Disease Detection - CT6057NI  
**Framework:** Streamlit + PyTorch  
