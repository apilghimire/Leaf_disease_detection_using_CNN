# Model Selection Justification

## Summary

The **MobileNetV2** was selected as the deployment model for the rice leaf disease
classification system based on a weighted evaluation across three criteria:
accuracy (50%), macro-F1 (30%), and inference latency (20%).

## Evaluation Results

| Model | Accuracy | Macro F1 | Latency (ms) | Weighted Score |
|---|---|---|---|---|
| Baseline CNN | 79.83% | 0.7321 | 62.31 | 0.2000  |
| Improved CNN | 85.66% | 0.8032 | 68.22 | 0.2543  |
| MobileNetV2 | 97.63% | 0.9678 | 62.61 | 0.9900 <- selected |

## Justification

The MobileNetV2 achieved the highest weighted score of **0.9900**,
driven by a test-set accuracy of **97.63%** and a macro-F1 of
**0.9678**. The macro-F1 score is particularly important for this
dataset because disease class distributions may be unequal in real-world deployment;
a model that performs well only on the most common class is not fit for clinical use.

## Trade-offs

Latency was weighted at 20% to reflect the real-time inference requirement of the
Chunk 3 HTML deployment. The winning model's latency of
**62.61 ms per image** is acceptable for a browser-based
classifier processing one frame every 200 ms (5 fps throttle).

## Most Confused Class Pair

The analysis identified **Rice__LeafBlast** being
misclassified as **Rice__BrownSpot** at a rate of
**7.9%** in the best model, suggesting
visual similarity between these two disease phenotypes warrants further data collection
or targeted augmentation in future work.

## Selected Model

- **Architecture:** MobileNetV2
- **Weights path:** `/content/rice_disease/models/final/finetune_best.pt`
- **Parameters:** 2,235,401
- **Test accuracy:** 97.63%
- **Macro F1:** 0.9678
