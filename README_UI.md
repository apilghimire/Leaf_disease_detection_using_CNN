# 🌾 Rice Leaf Disease Detection UI

A comprehensive web-based interface for detecting rice leaf diseases using trained CNN models. This application allows you to select different models, upload rice leaf images, and get detailed technical predictions with confidence scores and probability distributions.

## 📋 Table of Contents

- [Features](#features)
- [System Requirements](#system-requirements)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Usage Guide](#usage-guide)
- [Technical Details](#technical-details)
- [Project Structure](#project-structure)
- [Troubleshooting](#troubleshooting)

## ✨ Features

- **Multi-Model Selection**: Choose between different trained models (baseline, fine-tuned, improved)
- **Image Upload Interface**: User-friendly interface for uploading rice leaf images
- **Real-time Predictions**: Fast inference on CPU or GPU
- **Detailed Technical Output**: 
  - Class predictions with confidence scores
  - Raw logits from the neural network
  - Full probability distribution across all 9 disease classes
  - Top-5 predictions ranking
  - Visualization of model confidence
- **Responsive UI**: Built with Streamlit for a smooth, interactive experience
- **Device Detection**: Automatically detects and uses GPU if available

## System Requirements

### Hardware
- **Minimum**: Intel i5/Ryzen 5 or better, 8GB RAM
- **Recommended**: GPU (NVIDIA/AMD with CUDA support), 16GB+ RAM
- **Storage**: ~500MB for models and application

### Software
- **Python**: 3.9 or higher
- **Operating System**: Windows, macOS, or Linux
- **Virtual Environment**: Already exists (.venv)

## 🚀 Installation

### Step 1: Activate Virtual Environment

```bash
# Navigate to project directory
cd "Leaf_disease_detection_using_CNN"

# Activate virtual environment
source .venv/bin/activate          # macOS/Linux
# OR
.venv\Scripts\activate              # Windows
```

### Step 2: Install Required Packages

All dependencies are already in `requirements.txt`. Install them:

```bash
pip install -q streamlit
```

The following packages should already be installed (included in requirements.txt):
- `torch` and `torchvision` - Deep learning framework
- `Pillow` - Image processing
- `matplotlib` - Visualization
- `numpy` - Numerical operations
- `PyYAML` - Configuration handling

To ensure all dependencies are installed:

```bash
pip install -q -r requirements.txt
```

### Step 3: Verify Model Files

The application expects trained models in `models/final/` directory:

```
models/
├── final/
│   ├── baseline_best.pt         Baseline model
│   ├── finetune_best.pt         Fine-tuned model
│   └── improved_best.pt         Improved model
└── checkpoints/
```

Verify models exist:

```bash
ls -la models/final/
```

Expected output:
```
-rw-r--r--  baseline_best.pt
-rw-r--r--  finetune_best.pt
-rw-r--r--  improved_best.pt
```

## ⚡ Quick Start

### Launch the Application

```bash
# Make sure .venv is activated
streamlit run app.py
```

Expected output:
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501

  Tip: Some browsers don't update the app automatically. Hard refresh (F5).
```

Your browser should automatically open. If not, visit: **http://localhost:8501**

### Stop the Application

Press `Ctrl+C` in the terminal running the Streamlit app.

## 📖 Usage Guide

### 1. **Select a Model**

In the left sidebar under "⚙️ Configuration":
- Click the dropdown under "Select Model:"
- Choose one of the available models:
  - `baseline_best.pt` - Original trained model
  - `finetune_best.pt` - Model with fine-tuned weights
  - `improved_best.pt` - Enhanced model with improvements

Once selected, you should see:  Model '[name]' loaded successfully

### 2. **Upload an Image**

In the left panel under "Image Upload":
- Click "Browse files" button
- Select a JPG, JPEG, or PNG image of a rice leaf
- Supported formats: `.jpg`, `.jpeg`, `.png`
- Recommended image size: 224×224 pixels (will be resized automatically)

**Best Practices for Images:**
- High contrast between leaf and background
- Good lighting conditions
- Clear view of the affected area
- Multiple angles for complex diseases

### 3. **View Predictions**

Once an image is uploaded, the application automatically:
1. Preprocesses the image (resizing, normalization)
2. Runs inference through the selected model
3. Displays results with technical details

### 4. **Interpret Technical Details**

The right panel shows:

#### **Predicted Class & Confidence**
```
Predicted Class: Rice__LeafBlast
Confidence: 94.23%
```
- **Predicted Class**: The disease detected by the model
- **Confidence**: Probability score (0-100%)

#### **Raw Logits** (expand to view)
Raw output values from the neural network before probability conversion.
- Larger values indicate higher preference for that class
- Used internally by softmax to compute probabilities

#### **Class Probability Distribution** (expanded by default)
Visual and tabular representation:
- **Bar Chart**: Green = predicted class, blue = other classes
- **Probabilities**: 0.0000 to 1.0000 format
- **Percentage**: 0.00% to 100.00% format
- **Total**: All probabilities sum to 100%

#### **Top-5 Predictions** (expanded by default)
Ranked list of the 5 most confident predictions:
```
#1  Rice__LeafBlast         ████████████████ 94.23%
#2  Rice__LeafScald         ██░░░░░░░░░░░░░░  3.45%
#3  Rice__Healthy           ░░░░░░░░░░░░░░░░  1.20%
...
```

#### **Model & Processing Information** (expandable)
Technical metadata:
- Model name and architecture
- Number of classes (9)
- Input resolution (224×224)
- Normalization parameters
- Processing timestamp

## Technical Details

### Model Architecture

All models use **MobileNetV2** pre-trained on ImageNet:
- Base model: Efficient architecture optimized for mobile/embedded devices
- Fine-tuned for: 9 rice leaf disease classification
- Input size: 224×224 RGB images
- Output: 9-class probability distribution

### Preprocessing Pipeline

1. **Resize**: Input image → 224×224 pixels
2. **Convert**: Ensure RGB color space
3. **Normalize**: Apply ImageNet normalization
   - Mean: [0.485, 0.456, 0.406]
   - Std: [0.229, 0.224, 0.225]

### Disease Classes (9 Total)

| Index | Class Name | Common Symptoms |
|-------|-----------|-----------------|
| 0 | Rice__BacterialLeafBlight | Yellow stripes, lesions |
| 1 | Rice__BrownSpot | Oval brown spots |
| 2 | Rice__Healthy | No lesions/discoloration |
| 3 | Rice__Hispa | White stripes, feeding marks |
| 4 | Rice__LeafBlast | Diamond-shaped gray lesions |
| 5 | Rice__LeafScald | Longitudinal stripes |
| 6 | Rice__LeafSmut | Black powdery appearance |
| 7 | Rice__NarrowBrownLeafSpot | Brown, narrow lesions |
| 8 | Rice__NeckBlast | Dark lesions on neck region |

### Inference Pipeline

```
Input Image
    ↓
Preprocess (resize, normalize)
    ↓
Forward Pass (MobileNetV2)
    ↓
Raw Logits (9 values)
    ↓
Softmax → Probabilities
    ↓
Argmax → Predicted Class
    ↓
Display Results
```

### Device Handling

- **GPU Available**: Uses CUDA for acceleration (~100x faster)
- **CPU Fallback**: Automatic fallback to CPU if no GPU
- **Typical Inference Time**:
  - GPU: ~50-100 ms
  - CPU: ~500-1000 ms

## Project Structure

```
Leaf_disease_detection_using_CNN/
├── app.py                          # Main Streamlit application
├── model_utils.py                  # Model loading and inference utilities
├── README.md                       # This file
├── requirements.txt                # Python dependencies
├── .venv/                          # Virtual environment (ACTIVATE THIS)
│
├── models/
│   ├── final/
│   │   ├── baseline_best.pt
│   │   ├── finetune_best.pt
│   │   └── improved_best.pt
│   └── checkpoints/                # Training checkpoints (not used in UI)
│
├── configs/
│   └── dataset_config.json         # Dataset configuration (loaded by app)
│
├── data/
│   ├── raw/                        # Original dataset
│   └── processed/                  # Processed data
│
├── evaluation/                     # Model evaluation results
├── logs/                           # Training logs
└── model_traini_and_evaluation.ipynb  # Training notebook
```

## Troubleshooting

### Issue: "No module named 'streamlit'"

**Solution:**
```bash
source .venv/bin/activate  # or .venv\Scripts\activate on Windows
pip install -q streamlit
```

### Issue: "No models found in models/final/ directory"

**Solution:**
- Verify models exist: `ls models/final/`
- Ensure model names end with `.pt`
- Check file permissions: `chmod +r models/final/*.pt`

### Issue: "RuntimeError: CUDA out of memory"

**Solution:**
- Models will automatically fall back to CPU
- Close other GPU-intensive applications
- Restart Streamlit app: `Ctrl+C` then `streamlit run app.py`

### Issue: Application runs slowly on predictions

**Solutions:**
- **First run is slow**: Streamlit caches models; reload page to use cache
- **GPU not detected**: Check CUDA installation
- **Image too large**: App resizes to 224×224; pre-process for faster loading

### Issue: Image upload fails or shows black

**Solution:**
- Check image format (must be JPG, JPEG, or PNG)
- Verify file is not corrupted: try opening in image viewer first
- Try a different image file

### Issue: Predictions seem incorrect

**Considerations:**
- **Model Accuracy**: Models achieve ~95% accuracy on test set
- **Image Quality**: Low-quality images may affect predictions
- **Class Similarity**: Some diseases have visually similar symptoms
- **Try different models**: Compare predictions across all 3 models

## 🎯 Understanding Prediction Confidence

### High Confidence (>90%)
- Model is very certain about the prediction
- Generally reliable for decision-making
- Safe to act on the recommendation

### Medium Confidence (70-90%)
- Model is reasonably confident
- Results should be verified by domain expert
- Consider ensemble predictions from all 3 models

### Low Confidence (<70%)
- Model is uncertain
- **Do not rely solely on this prediction**
- Recommendation: Have a human expert review
- Image quality may be poor; try retaking photo

## 📊 Model Comparison

To compare predictions across models:
1. Upload the same image
2. Switch models in the sidebar
3. Observe differences in confidence scores
4. Check Top-5 predictions for consensus

**Tips:**
- If all 3 models predict the same class: Very high confidence
- If models disagree: Image may be ambiguous or low quality
- Majority vote among models is often more reliable

## 💡 Tips for Best Results

1. **Image Capture:**
   - Use good lighting (natural daylight preferred)
   - Focus on affected areas
   - Avoid shadows and reflections
   - Include portions of healthy and diseased leaf

2. **Preprocessing:**
   - App automatically resizes to 224×224
   - Ensure leaf is the main subject
   - Minimize background clutter

3. **Interpreting Results:**
   - Check confidence score first
   - Look at Top-5 predictions
   - Compare across all 3 models for consensus
   - When uncertain, consult an agronomist

4. **Performance Optimization:**
   - Use GPU when available for faster inference
   - Close unnecessary applications
   - Use modern browser (Chrome, Firefox, Safari)

## 📞 Support & Feedback

For issues or questions:
1. Check **Troubleshooting** section
2. Verify project structure matches `📁 Project Structure`
3. Ensure virtual environment is activated
4. Check all dependencies are installed: `pip list`

## 📚 Additional Resources

- **PyTorch Documentation**: https://pytorch.org/docs/
- **Streamlit Documentation**: https://docs.streamlit.io/
- **MobileNetV2 Paper**: https://arxiv.org/abs/1801.04381

## 📄 License

This project is part of CT6057NI Computer Vision Coursework. See LICENSE file for details.

## ✅ Checklist Before Running

- [ ] Virtual environment activated (`source .venv/bin/activate`)
- [ ] All dependencies installed (`pip install -q -r requirements.txt`)
- [ ] Models exist in `models/final/` (3 .pt files)
- [ ] Configuration file exists: `configs/dataset_config.json`
- [ ] Both app files present: `app.py` and `model_utils.py`
- [ ] Streamlit installed: `pip install -q streamlit`

---

**Ready to get started?** Run this command:

```bash
streamlit run app.py
```

**Happy disease detection! 🌾🔍**
