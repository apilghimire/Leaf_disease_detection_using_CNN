# 🌾 QUICK START GUIDE - RICE LEAF DISEASE DETECTION UI

## ⚡ 30-Second Quick Start

### macOS/Linux:
```bash
# 1. Activate environment
source .venv/bin/activate

# 2. Install Streamlit (if needed)
pip install -q streamlit

# 3. Launch app
streamlit run app.py
```

### Windows:
```bash
# 1. Activate environment
.venv\Scripts\activate

# 2. Install Streamlit (if needed)
pip install -q streamlit

# 3. Launch app
streamlit run app.py
```

**That's it!** The app opens automatically in your browser at `http://localhost:8501`

---

## 📋 What You Can Do

### 1️⃣ Select a Model
- Click dropdown in left sidebar
- Choose from: `baseline_best`, `finetune_best`, `improved_best`
- Wait for ✅ confirmation

### 2️⃣ Upload Image
- Click "Browse files"
- Select JPG, PNG, or JPEG of rice leaf
- App displays the image

### 3️⃣ See Results
- **Green bar** = predicted class
- **Confidence** = how sure the model is (0-100%)
- **Bar chart** = probability for all 9 diseases
- **Top-5** = ranked predictions

---

## 🔧 Troubleshooting

| Problem | Solution |
|---------|----------|
| "streamlit: command not found" | `pip install -q streamlit` |
| "No models found" | Check `models/final/` has 3 `.pt` files |
| App is slow | Models are cached; refresh browser |
| Image upload fails | Use JPG, PNG, or JPEG format |
| GPU not used | Install torch with CUDA support |

---

## 📊 Technical Details at a Glance

```
Model Type:     MobileNetV2 (CNN)
Classes:        9 rice leaf diseases
Input Size:     224×224 pixels
Accuracy:       ~95% on test set
Device:         GPU (auto-fallback to CPU)
Inference Time: ~50-100ms (GPU) or ~500-1000ms (CPU)
```

---

## 📁 Key Files

| File | Purpose |
|------|---------|
| `app.py` | Main Streamlit application |
| `model_utils.py` | Model loading & inference utilities |
| `verify_setup.py` | Check if everything is configured |
| `example_usage.py` | Python examples of using the model programmatically |
| `README_UI.md` | Complete documentation |

---

## 🚀 Advanced Usage (Python Script)

```python
from model_utils import load_model_by_name
from PIL import Image

# Load model
model = load_model_by_name("improved_best")

# Make prediction
image = Image.open("rice_leaf.jpg")
results = model.predict(image)

# Use results
print(f"Disease: {results['predicted_class']}")
print(f"Confidence: {results['confidence']:.2%}")
```

See `example_usage.py` for more examples.

---

## 🎯 Understanding Predictions

### Confidence Interpretation:
- **90-100%** ✅ Very confident → Reliable
- **70-90%** ⚠️ Reasonably confident → Verify
- **Below 70%** ❌ Not confident → Review manually

### Top-5 Predictions:
Shows the 5 most likely diseases. If all models agree on top prediction = **very reliable**

### Raw Logits:
Internal neural network outputs before converting to probabilities. Larger = more confident for that class.

---

## 🎨 Disease Classes (9 Total)

1. 🌾 **Bacterial Leaf Blight** - Yellow stripes, lesions
2. 🟤 **Brown Spot** - Oval brown spots
3. 💚 **Healthy** - No lesions
4. 🐛 **Hispa** - White stripes from insect damage
5. 💎 **Leaf Blast** - Diamond-shaped gray lesions
6. 📏 **Leaf Scald** - Longitudinal stripes
7. ⚫ **Leaf Smut** - Black powdery coating
8. 🔶 **Narrow Brown Leaf Spot** - Thin brown lesions
9. 🎯 **Neck Blast** - Lesions on leaf neck

---

## 🔄 Comparing Models

To compare all 3 models on same image:
1. Upload image
2. Get prediction from `Model 1`
3. Switch model in sidebar
4. Compare confidence scores
5. If all models agree → Very high confidence!

---

## 💾 Exiting the App

- **Terminal**: Press `Ctrl+C`
- **Browser**: Just close the tab
- **Virtual Env**: `deactivate`

---

## 🆘 Getting Help

1. **Setup Issues**: Run `python verify_setup.py`
2. **Detailed Guide**: See `README_UI.md`
3. **Code Examples**: See `example_usage.py`
4. **File Structure**: Check project root directory

---

## ✅ Pre-Launch Checklist

- [ ] `.venv` activated?
- [ ] Models exist in `models/final/`?
- [ ] Have image to test?
- [ ] Streamlit installed? (`pip install -q streamlit`)

---

## 🎓 Learning Resources

- **PyTorch**: https://pytorch.org/docs/
- **Streamlit**: https://docs.streamlit.io/
- **MobileNetV2 Paper**: https://arxiv.org/abs/1801.04381

---

**Ready? Run:** `streamlit run app.py` 🚀
