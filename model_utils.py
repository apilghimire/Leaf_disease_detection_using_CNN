"""
Utility functions for model loading, inference, and preprocessing
Used by the Streamlit application and other scripts
"""

import torch
import torch.nn as nn
import numpy as np
from pathlib import Path
import json
from PIL import Image
import torchvision.models as models
import torchvision.transforms as transforms
from typing import Dict, Tuple


class RiceLeafDiseaseModel:
    """Wrapper class for rice leaf disease detection model"""
    
    def __init__(self, model_path: str, config_path: str = "configs/dataset_config.json"):
        """
        Initialize model wrapper
        
        Args:
            model_path: Path to saved model checkpoint
            config_path: Path to dataset configuration JSON
        """
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model_path = model_path
        
        # Load configuration
        with open(config_path) as f:
            self.config = json.load(f)
        
        self.class_names = self.config["class_names"]
        self.num_classes = self.config["num_classes"]
        self.input_size = self.config["input_size"]
        self.mean = np.array(self.config["mean"])
        self.std = np.array(self.config["std"])
        
        # Load checkpoint to inspect architecture
        checkpoint = torch.load(model_path, map_location=self.device, weights_only=False)
        
        # Extract state dict
        if isinstance(checkpoint, dict) and 'model_state_dict' in checkpoint:
            state_dict = checkpoint['model_state_dict']
        else:
            state_dict = checkpoint
        
        # Build and load model
        self.model = self._build_and_load_model(state_dict)
        self.model.to(self.device)
        self.model.eval()
    
    def _build_and_load_model(self, state_dict: dict) -> nn.Module:
        """Build model and load weights, handling various checkpoint formats"""
        
        # Create base MobileNetV2 model
        model = models.mobilenet_v2(weights=models.MobileNet_V2_Weights.IMAGENET1K_V1)
        
        # Inspect checkpoint to determine classifier shape
        classifier_out_features = self.num_classes
        classifier_in_features = 1280  # Default MobileNetV2
        
        for key in state_dict.keys():
            if 'classifier.1.weight' in key or 'classifier.weight' in key:
                classifier_out_features = state_dict[key].shape[0]
                classifier_in_features = state_dict[key].shape[1]
                break
        
        # If classifier input size differs from standard 1280, we need to adapt
        if classifier_in_features != 1280:
            # Add an adaptive average pooling layer to map any size to classifier input size
            # This is a workaround for models with different feature dimensions
            
            # Create a custom model wrapper
            class AdaptiveModel(nn.Module):
                def __init__(self, base_model, pool_size):
                    super().__init__()
                    self.features = base_model.features
                    self.avgpool = nn.AdaptiveAvgPool2d((1, 1))
                    # Reshape from (B, 1280, 1, 1) to (B, 1280)
                    self.flatten = nn.Flatten()
                    # Map from 1280 to classifier_in_features if different
                    if pool_size != 1280:
                        self.adapter = nn.Linear(1280, pool_size)
                    else:
                        self.adapter = None
                    self.classifier = nn.Sequential(
                        nn.Dropout(0.2),
                        nn.Linear(pool_size, classifier_out_features)
                    )
                
                def forward(self, x):
                    x = self.features(x)
                    x = self.avgpool(x)
                    x = self.flatten(x)
                    if self.adapter is not None:
                        x = self.adapter(x)
                    x = self.classifier(x)
                    return x
            
            model = AdaptiveModel(model, classifier_in_features)
        else:
            # Standard case: classifier layer handles the input
            model.classifier[1] = nn.Linear(classifier_in_features, classifier_out_features)
        
        # Try to load weights
        try:
            model.load_state_dict(state_dict, strict=True)
        except RuntimeError:
            # Flexible loading if architecture doesn't exactly match
            model.load_state_dict(state_dict, strict=False)
        
        return model
    
    def preprocess_image(self, image: Image.Image) -> torch.Tensor:
        """
        Preprocess image for model inference
        
        Args:
            image: PIL Image object
        
        Returns:
            Preprocessed image tensor
        """
        # Resize
        image = image.resize((self.input_size[0], self.input_size[1]))
        
        # Convert to RGB
        if image.mode != "RGB":
            image = image.convert("RGB")
        
        # Normalize and convert to tensor
        transform = transforms.Compose([
            transforms.ToTensor(),
            transforms.Normalize(mean=self.mean, std=self.std)
        ])
        
        image_tensor = transform(image).unsqueeze(0)
        return image_tensor
    
    def predict(self, image: Image.Image) -> Dict:
        """
        Run inference on image
        
        Args:
            image: PIL Image object
        
        Returns:
            Dictionary with prediction results
        """
        image_tensor = self.preprocess_image(image)
        
        with torch.no_grad():
            image_tensor = image_tensor.to(self.device)
            outputs = self.model(image_tensor)
            probabilities = torch.nn.functional.softmax(outputs, dim=1)
            confidence, predicted_class = torch.max(probabilities, 1)
        
        # Convert to CPU
        prob_cpu = probabilities[0].cpu().numpy()
        logits_cpu = outputs[0].cpu().numpy()
        pred_class_idx = predicted_class[0].item()
        conf_score = confidence[0].item()
        
        return {
            "predicted_class": self.class_names[pred_class_idx],
            "predicted_class_idx": pred_class_idx,
            "confidence": conf_score,
            "all_probabilities": prob_cpu,
            "raw_logits": logits_cpu,
            "class_names": self.class_names
        }
    
    def predict_from_path(self, image_path: str) -> Dict:
        """
        Run inference from image file path
        
        Args:
            image_path: Path to image file
        
        Returns:
            Dictionary with prediction results
        """
        image = Image.open(image_path)
        return self.predict(image)


def get_available_models(models_dir: str = "models/final") -> list:
    """Get list of available model files"""
    models_path = Path(models_dir)
    return [m.stem for m in models_path.glob("*.pt")]


def load_model_by_name(model_name: str, models_dir: str = "models/final") -> RiceLeafDiseaseModel:
    """Load model by name"""
    model_path = Path(models_dir) / f"{model_name}.pt"
    return RiceLeafDiseaseModel(str(model_path))
