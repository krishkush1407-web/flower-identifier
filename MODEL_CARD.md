# Model Card: Flower Identifier

## Model details

* **Type:** image classifier. MobileNetV2 (ImageNet weights) with a new 5-class head. The top 30 layers were fine-tuned at learning rate 1e-5.
* **Input:** RGB photo resized to 224 x 224. **Output:** 5 probabilities (softmax).
* **Classes:** daisy, dandelion, roses, sunflowers, tulips
* **Author:** Krish Kushwaha  |  **Date:** 12 December 2026

## Intended use

Identifying 5 common garden flowers in clear photos, as a proof of concept for a plant-shop "snap and identify" feature.

## Not intended for

* Any other plant or flower
* Deciding whether a plant is safe to eat, touch, or give to pets
* Medical, scientific, or safety decisions

## Training data

TensorFlow Flowers, 3,670 photos (CC BY 2.0), split 70/15/15, stratified, random\_state=42:
2,569 train / 550 validation / 551 test photos. Photos per class: daisy 633, dandelion 898, roses 641, sunflowers 699, tulips 799.
Augmentation (flip, rotation, zoom, contrast) was used in training only. The test set was used once, for the final evaluation.

## Performance

|Model|Validation accuracy|Test accuracy|
|-|-|-|
|Baseline CNN from scratch|62.91% (epoch 15)|64.6%|
|MobileNetV2, frozen base|89.27%|not measured|
|MobileNetV2 + fine-tuning (final model)|90.18%|89.8%|

Per-class results of the final model on the 551 test photos (56 mistakes):

|Class|Precision|Recall|
|-|-|-|
|daisy|0.804|0.947|
|dandelion|0.968|0.904|
|roses|0.885|0.885|
|sunflowers|0.969|0.886|
|tulips|0.868|0.875|

* Lowest recall: tulips (0.875). Most confused pair: roses and tulips (10 tulips predicted as roses, 8 roses as tulips).
* Daisy has the lowest precision (0.804): other flowers, mainly dandelions (9) and sunflowers (8), were wrongly called daisy.
* **Confidence threshold 70%:** the app answers 88% of photos and is correct on 94.5% of those answers (89.8% with no threshold).

## Known limitations

* Only 5 classes. The model always picks one of them unless the confidence threshold says "not sure".
* Out-of-scope inputs are not reliably caught. In my tests an orchid and a bicycle received confident flower predictions, so the 70% threshold does not guarantee a "not sure" answer for them.
* Confident mistakes happen: the 12 most confident errors had 89-98% confidence.
* Error analysis of those 12 mistakes: 5 genuinely hard (close-ups showing only the petals of a sunflower, unopened rose buds, a backlit dandelion), 3 photos with several flowers or other objects, 2 unusual colour (a pale dandelion, a black and white dandelion), 2 questionable labels (a teacup with a rose pattern, pink flowers that look like peonies).
* Close-ups of sunflower petals without the dark centre are often called daisy.
* Classes are slightly imbalanced (dandelion has about 40% more photos than daisy).
* Performance on photos very different from the dataset (other cameras, lighting, backgrounds) is untested beyond a handful of my own photos.

## Ethical considerations

* **Licence:** the photos are CC BY 2.0. Attribution is required if photos are republished. Photographer credits are in LICENSE.txt in the download. No photos are included in this repository.
* **Citation:** The TensorFlow Team (2019). Flowers. http://download.tensorflow.org/example\_images/flower\_photos.tgz
* **Privacy:** uploaded photos may contain people or private places. Do not upload private photos to a shared demo link.
* **Safety:** plant identification apps can be dangerous if trusted for decisions about eating or touching plants. This app must not be used for that.

## How to report problems

\[contact email:krishkush1407@gamil.com or GitHub issues link:https://github.com/krishkush1407-web/flower-identifier/issues]

