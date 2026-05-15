"""
Rice Leaf Disease Detection - Streamlit UI Application
Allows users to select models and perform inference on uploaded images
"""

import streamlit as st
import torch
import torch.nn as nn
import numpy as np
from PIL import Image
import json
from pathlib import Path
import sys
import torchvision.models as models
import torchvision.transforms as transforms
from datetime import datetime

# ==================== Configuration ====================
CONFIG_PATH = Path("configs/dataset_config.json")
MODELS_DIR = Path("models/final")

# Load configuration
with open(CONFIG_PATH) as f:
    config = json.load(f)

CLASS_NAMES = config["class_names"]
NUM_CLASSES = config["num_classes"]
INPUT_SIZE = config["input_size"]
MEAN = np.array(config["mean"])
STD = np.array(config["std"])

# ==================== Device Setup ====================
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# ==================== Model Architecture ====================
def create_model(num_classes=NUM_CLASSES):
    """Create MobileNetV2 model for rice leaf disease classification"""
    model = models.mobilenet_v2(weights=models.MobileNet_V2_Weights.IMAGENET1K_V1)
    # Modify classifier
    model.classifier[1] = nn.Linear(model.classifier[1].in_features, num_classes)
    return model

# ==================== Model Loading ====================
@st.cache_resource
def load_model(model_path):
    """Load trained model from checkpoint with adaptive architecture"""
    checkpoint = torch.load(model_path, map_location=DEVICE, weights_only=False)
    
    # Handle both formats
    if isinstance(checkpoint, dict) and 'model_state_dict' in checkpoint:
        state_dict = checkpoint['model_state_dict']
    else:
        state_dict = checkpoint
    
    # Create base MobileNetV2
    model = models.mobilenet_v2(weights=models.MobileNet_V2_Weights.IMAGENET1K_V1)
    
    # Inspect classifier dimensions from checkpoint
    classifier_out_features = NUM_CLASSES
    classifier_in_features = 1280
    
    for key, value in state_dict.items():
        if 'classifier.1.weight' in key or 'classifier.weight' in key:
            classifier_out_features = value.shape[0]
            classifier_in_features = value.shape[1]
            break
    
    # If classifier input differs from standard, create adaptive model
    if classifier_in_features != 1280:
        class AdaptiveModel(nn.Module):
            def __init__(self, base_model, pool_size, num_out):
                super().__init__()
                self.features = base_model.features
                self.avgpool = nn.AdaptiveAvgPool2d((1, 1))
                self.flatten = nn.Flatten()
                if pool_size != 1280:
                    self.adapter = nn.Linear(1280, pool_size)
                else:
                    self.adapter = None
                self.classifier = nn.Sequential(
                    nn.Dropout(0.2),
                    nn.Linear(pool_size, num_out)
                )
            
            def forward(self, x):
                x = self.features(x)
                x = self.avgpool(x)
                x = self.flatten(x)
                if self.adapter is not None:
                    x = self.adapter(x)
                x = self.classifier(x)
                return x
        
        model = AdaptiveModel(model, classifier_in_features, classifier_out_features)
    else:
        model.classifier[1] = nn.Linear(classifier_in_features, classifier_out_features)
    
    model.to(DEVICE)
    
    # Load weights with flexible matching
    try:
        model.load_state_dict(state_dict, strict=True)
    except RuntimeError:
        model.load_state_dict(state_dict, strict=False)
    
    model.eval()
    return model

# ==================== Image Processing ====================
def preprocess_image(image: Image.Image) -> torch.Tensor:
    """Preprocess image for model inference"""
    # Resize
    image = image.resize((INPUT_SIZE[0], INPUT_SIZE[1]))
    
    # Convert to RGB if grayscale
    if image.mode != "RGB":
        image = image.convert("RGB")
    
    # Convert to tensor and normalize
    transform = transforms.Compose([
        transforms.ToTensor(),
        transforms.Normalize(mean=MEAN, std=STD)
    ])
    
    image_tensor = transform(image).unsqueeze(0)  # Add batch dimension
    return image_tensor

# ==================== Inference ====================
def predict(model, image_tensor: torch.Tensor) -> dict:
    """Run inference and return predictions with confidence scores"""
    with torch.no_grad():
        image_tensor = image_tensor.to(DEVICE)
        outputs = model(image_tensor)
        probabilities = torch.nn.functional.softmax(outputs, dim=1)
        confidence, predicted_class = torch.max(probabilities, 1)
    
    # Convert to CPU for display
    prob_cpu = probabilities[0].cpu().numpy()
    pred_class_idx = predicted_class[0].item()
    conf_score = confidence[0].item()
    
    return {
        "predicted_class": CLASS_NAMES[pred_class_idx],
        "predicted_class_idx": pred_class_idx,
        "confidence": conf_score,
        "all_probabilities": prob_cpu,
        "raw_logits": outputs[0].cpu().numpy()
    }

# ==================== Streamlit UI ====================
st.set_page_config(
    page_title="Rice Leaf Disease Detection",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Title and description
st.title("🌾 Rice Leaf Disease Detection System")
st.markdown("""
This application uses a trained CNN model to detect rice leaf diseases from images.
Upload a photo of a rice leaf and select a model to see predictions with technical details.
""")

# ==================== Sidebar Configuration ====================
st.sidebar.header("⚙️ Configuration")

# Model selection
available_models = list(MODELS_DIR.glob("*.pt"))
if not available_models:
    st.error("No models found in models/final/ directory")
    st.stop()

model_names = [m.stem for m in available_models]
selected_model_name = st.sidebar.selectbox(
    "Select Model:",
    model_names,
    help="Choose which trained model to use for inference"
)

selected_model_path = MODELS_DIR / f"{selected_model_name}.pt"

# Load the model
try:
    model = load_model(str(selected_model_path))
    st.sidebar.success(f"Model '{selected_model_name}' loaded successfully")
except Exception as e:
    st.sidebar.error(f"Error loading model: {str(e)}")
    st.stop()

# Device information
st.sidebar.info(f"Device: {DEVICE}\nClasses: {NUM_CLASSES}\nInput Size: {INPUT_SIZE[0]}x{INPUT_SIZE[1]}")

# ==================== Main Content ====================
col1, col2 = st.columns(2)

# Left column: Image upload and display
with col1:
    st.header("Image Upload")
    
    uploaded_file = st.file_uploader(
        "Upload a rice leaf image (JPG, PNG, JPEG)",
        type=["jpg", "jpeg", "png"],
        help="Select an image of a rice leaf to analyze"
    )
    
    if uploaded_file is not None:
        # Load and display image
        image = Image.open(uploaded_file)
        st.image(image, caption="Uploaded Image", use_column_width=True)
        
        # Image information
        st.subheader("Image Information")
        img_info = {
            "Format": image.format,
            "Size (pixels)": f"{image.width} × {image.height}",
            "Mode": image.mode,
            "Upload time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        for key, value in img_info.items():
            st.write(f"**{key}:** {value}")

# Right column: Predictions and technical details
with col2:
    st.header("Prediction Results")
    
    if uploaded_file is not None:
        # Run inference
        try:
            # Show loading state
            with st.spinner("Running inference..."):
                image_tensor = preprocess_image(image)
                results = predict(model, image_tensor)
            
            # Main prediction
            st.success("Inference Complete!")
            
            # Predicted class - prominent display
            pred_class = results["predicted_class"]
            confidence = results["confidence"]
            
            col_pred1, col_pred2 = st.columns(2)
            with col_pred1:
                st.metric("Predicted Class", pred_class)
            with col_pred2:
                st.metric("Confidence", f"{confidence:.2%}")
            
            # ==================== Technical Details ====================
            st.divider()
            st.subheader("Technical Details")
            
            # Raw logits
            with st.expander(" Raw Logits (Model Output)", expanded=False):
                logits = results["raw_logits"]
                st.write("Raw output values from the neural network before softmax:")
                logits_df = {
                    "Class": CLASS_NAMES,
                    "Logit": [f"{l:.4f}" for l in logits]
                }
                st.write(logits_df)
            
            # Probability distribution
            with st.expander("Class Probability Distribution", expanded=True):
                probs = results["all_probabilities"]
                
                # Create visualization
                import matplotlib.pyplot as plt
                fig, ax = plt.subplots(figsize=(10, 6))
                colors = ['#2ecc71' if i == results["predicted_class_idx"] else '#3498db' 
                         for i in range(len(CLASS_NAMES))]
                bars = ax.barh(CLASS_NAMES, probs, color=colors)
                ax.set_xlabel("Probability")
                ax.set_title("Model Confidence for Each Class")
                ax.set_xlim([0, 1])
                
                # Add value labels
                for bar in bars:
                    width = bar.get_width()
                    ax.text(width, bar.get_y() + bar.get_height()/2,
                           f'{width:.2%}', ha='left', va='center', fontsize=9)
                
                plt.tight_layout()
                st.pyplot(fig)
                
                # Show as table
                st.write("**Probability Scores:**")
                prob_df = {
                    "Class": CLASS_NAMES,
                    "Probability": [f"{p:.4f}" for p in probs],
                    "Percentage": [f"{p*100:.2f}%" for p in probs]
                }
                st.table(prob_df)
            
            # Top-K predictions
            with st.expander("Top-5 Predictions", expanded=True):
                top_k = 5
                top_indices = np.argsort(probs)[::-1][:top_k]
                
                for rank, idx in enumerate(top_indices, 1):
                    col_rank, col_class, col_prob = st.columns([0.5, 2, 1])
                    with col_rank:
                        st.write(f"**#{rank}**")
                    with col_class:
                        st.write(f"**{CLASS_NAMES[idx]}**")
                    with col_prob:
                        st.progress(float(probs[idx]))
                        st.write(f"{probs[idx]:.2%}")
            
            # Model and processing info
            with st.expander("Model & Processing Information", expanded=False):
                tech_info = f"""
                **Model:** {selected_model_name}
                **Architecture:** MobileNetV2
                **Number of Classes:** {NUM_CLASSES}
                **Input Resolution:** {INPUT_SIZE[0]}×{INPUT_SIZE[1]} pixels
                **Device:** {DEVICE}
                **Preprocessing Normalization:**
                - Mean: {MEAN}
                - Std: {STD}
                **Prediction Timestamp:** {datetime.now().strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]}
                """
                st.write(tech_info)
        
        except Exception as e:
            st.error(f"Error during inference: {str(e)}")
            import traceback
            st.error(traceback.format_exc())
    else:
        st.info("Upload an image to see predictions and technical details")

# ==================== Footer ====================
st.divider()
st.markdown("""
---
**Rice Leaf Disease Detection System** | CT6057NI Computer Vision Coursework
- **Model Type:** Convolutional Neural Network (MobileNetV2)
- **Supported Diseases:** 9 rice leaf disease classes
- **Framework:** PyTorch
""")
