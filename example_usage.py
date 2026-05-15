"""
Example usage of the Rice Leaf Disease Detection model
Demonstrates how to use model_utils.py programmatically
"""

from model_utils import RiceLeafDiseaseModel, get_available_models, load_model_by_name
from PIL import Image
import json
from pathlib import Path


def example_1_list_available_models():
    """Example 1: List all available models"""
    print("=" * 60)
    print("EXAMPLE 1: List Available Models")
    print("=" * 60)
    
    models = get_available_models()
    print(f"Found {len(models)} models:")
    for i, model_name in enumerate(models, 1):
        print(f"  {i}. {model_name}")
    print()


def example_2_load_and_predict():
    """Example 2: Load a model and make a prediction"""
    print("=" * 60)
    print("EXAMPLE 2: Load Model and Make Prediction")
    print("=" * 60)
    
    # Load model by name
    model_name = "baseline_best"
    print(f"Loading model: {model_name}")
    model = load_model_by_name(model_name)
    print(f"✓ Model loaded successfully\n")
    
    # Predict from image path
    # NOTE: Replace with actual image path
    image_path = "sample_image.jpg"  # Example path
    
    if Path(image_path).exists():
        print(f"Making prediction on: {image_path}")
        results = model.predict_from_path(image_path)
        
        print(f"\nPrediction Results:")
        print(f"  Predicted Class: {results['predicted_class']}")
        print(f"  Confidence: {results['confidence']:.2%}")
        print(f"  Class Index: {results['predicted_class_idx']}")
    else:
        print(f"Note: {image_path} not found")
        print("      To test, provide an actual rice leaf image path")
    print()


def example_3_compare_models():
    """Example 3: Compare predictions across all models"""
    print("=" * 60)
    print("EXAMPLE 3: Compare Predictions Across Models")
    print("=" * 60)
    
    models = get_available_models()
    
    image_path = "sample_image.jpg"  # Example path
    
    if not Path(image_path).exists():
        print(f"Note: {image_path} not found")
        print("      To test, provide an actual rice leaf image path")
        print("\nExample usage:")
        print("  image = Image.open('path/to/rice_leaf.jpg')")
        print("  for model_name in get_available_models():")
        print("      model = load_model_by_name(model_name)")
        print("      results = model.predict(image)")
        print("      print(f'{model_name}: {results[\"predicted_class\"]}')")
        return
    
    image = Image.open(image_path)
    
    print(f"Comparing predictions for: {image_path}\n")
    
    results_summary = []
    for model_name in models:
        model = load_model_by_name(model_name)
        results = model.predict(image)
        
        results_summary.append({
            'model': model_name,
            'class': results['predicted_class'],
            'confidence': results['confidence']
        })
        
        print(f"{model_name:20} → {results['predicted_class']:30} ({results['confidence']:.2%})")
    
    # Find consensus
    classes = [r['class'] for r in results_summary]
    if len(set(classes)) == 1:
        print(f"\n✓ Consensus: All models agree on {classes[0]}")
    else:
        print(f"\n⚠️  Models disagree. Multiple predictions detected.")
    print()


def example_4_detailed_output():
    """Example 4: Get detailed prediction output"""
    print("=" * 60)
    print("EXAMPLE 4: Detailed Prediction Output")
    print("=" * 60)
    
    model_name = "improved_best"
    print(f"Loading model: {model_name}")
    model = load_model_by_name(model_name)
    
    image_path = "sample_image.jpg"  # Example path
    
    if not Path(image_path).exists():
        print(f"Note: {image_path} not found\n")
        print("To use this example with an actual image:")
        print("\n  model = load_model_by_name('improved_best')")
        print("  image = Image.open('path/to/rice_leaf.jpg')")
        print("  results = model.predict(image)")
        print("\n  # Access prediction components:")
        print("  print('Predicted class:', results['predicted_class'])")
        print("  print('Confidence:', results['confidence'])")
        print("  print('All probabilities:', results['all_probabilities'])")
        print("  print('Raw logits:', results['raw_logits'])")
        return
    
    image = Image.open(image_path)
    results = model.predict(image)
    
    print(f"\nDetailed Results:\n")
    print(f"Predicted Class: {results['predicted_class']}")
    print(f"Class Index: {results['predicted_class_idx']}")
    print(f"Confidence Score: {results['confidence']:.4f}")
    print(f"Confidence Percentage: {results['confidence']*100:.2f}%")
    
    print(f"\nProbability Distribution (all {len(results['class_names'])} classes):")
    for class_name, prob in zip(results['class_names'], results['all_probabilities']):
        bar_length = int(prob * 40)
        bar = "█" * bar_length + "░" * (40 - bar_length)
        print(f"  {class_name:30} {bar} {prob:.4f} ({prob*100:5.2f}%)")
    
    print(f"\nRaw Logits (before softmax):")
    for class_name, logit in zip(results['class_names'], results['raw_logits']):
        print(f"  {class_name:30} {logit:8.4f}")
    print()


def example_5_programmatic_workflow():
    """Example 5: Complete programmatic workflow"""
    print("=" * 60)
    print("EXAMPLE 5: Complete Programmatic Workflow")
    print("=" * 60)
    
    print("This example shows a typical workflow:\n")
    
    code = """
# Step 1: Get available models
models = get_available_models()

# Step 2: Load preferred model
model = load_model_by_name("improved_best")

# Step 3: Load image
from PIL import Image
image = Image.open("path/to/rice_leaf.jpg")

# Step 4: Make prediction
results = model.predict(image)

# Step 5: Process results
if results['confidence'] > 0.9:
    print(f"High confidence: {results['predicted_class']}")
    action = "Apply treatment"
else:
    print(f"Low confidence: {results['predicted_class']}")
    action = "Review manually or take new image"

print(f"Recommended action: {action}")
"""
    
    print(code)
    print()


def print_api_reference():
    """Print API reference for using model_utils.py"""
    print("=" * 60)
    print("API REFERENCE")
    print("=" * 60)
    
    reference = """
CLASS: RiceLeafDiseaseModel
──────────────────────────

Constructor:
  RiceLeafDiseaseModel(model_path, config_path="configs/dataset_config.json")
  
  Args:
    model_path (str): Path to .pt model file
    config_path (str): Path to dataset_config.json
  
  Attributes:
    device: torch.device
    class_names: list of disease class names
    num_classes: int (9 for rice leaf diseases)
    input_size: [224, 224]
    mean, std: normalization parameters

Methods:
  predict(image: Image.Image) -> dict
    Run inference on PIL Image
    Returns: {
      'predicted_class': str,
      'predicted_class_idx': int,
      'confidence': float (0-1),
      'all_probabilities': np.array,
      'raw_logits': np.array,
      'class_names': list
    }
  
  predict_from_path(image_path: str) -> dict
    Run inference from image file path
    
  preprocess_image(image: Image.Image) -> torch.Tensor
    Preprocess image for model (returns tensor)


FUNCTIONS:
──────────

get_available_models(models_dir="models/final") -> list
  Returns list of available model names

load_model_by_name(model_name, models_dir="models/final") -> RiceLeafDiseaseModel
  Load model by name and return initialized model


EXAMPLE USAGE:
──────────────

from model_utils import load_model_by_name, get_available_models
from PIL import Image

# Load model
model = load_model_by_name("improved_best")

# Load image
image = Image.open("rice_leaf.jpg")

# Predict
results = model.predict(image)

# Access results
print(f"Disease: {results['predicted_class']}")
print(f"Confidence: {results['confidence']:.2%}")
print(f"Top probability: {max(results['all_probabilities']):.4f}")
"""
    
    print(reference)
    print()


def main():
    """Run all examples"""
    import sys
    
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + "  Rice Leaf Disease Detection - Usage Examples".center(58) + "║")
    print("╚" + "=" * 58 + "╝")
    print("\n")
    
    # Run examples
    example_1_list_available_models()
    example_2_load_and_predict()
    example_3_compare_models()
    example_4_detailed_output()
    example_5_programmatic_workflow()
    print_api_reference()
    
    print("=" * 60)
    print("NOTES:")
    print("=" * 60)
    print("""
- All examples assume you're in the project root directory
- Replace 'sample_image.jpg' with actual image paths
- Images should be rice leaf photos (JPG, PNG, or JPEG)
- For GPU usage, ensure CUDA is installed and torch can access it
- See README_UI.md for detailed documentation
""")


if __name__ == "__main__":
    main()
