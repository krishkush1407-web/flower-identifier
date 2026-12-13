# Flower Identifier

Recognises 5 flowers (daisy, dandelion, roses, sunflowers, tulips) using
transfer learning with MobileNetV2, and shows a "not sure" message when its confidence is below 70%.

## Data
TensorFlow Flowers (3,670 photos, CC BY 2.0).
The TensorFlow Team (2019). Flowers. http://download.tensorflow.org/example_images/flower_photos.tgz
Photographer credits are in LICENSE.txt inside the download. The photos are not included in this repo.

## Results
| Model | Validation accuracy | Test accuracy |
|---|---|---|
| Baseline CNN (from scratch) | 62.91% | 64.6% |
| MobileNetV2, frozen base | 89.27% | not measured |
| MobileNetV2 + fine-tuning | 90.18% | 89.8% |

With a 70% confidence threshold the app answers 88% of photos and is correct on 94.5% of those answers.

## How to run
Training: open `notebooks/flower_classifier.ipynb` in Google Colab (GPU runtime), then Runtime -> Run all.

App: put `flower_model.keras` and `class_names.json` next to `app.py`, then
`pip install -r requirements.txt` and `python app.py`.

## Limitations
It knows only 5 flowers and can give confident answers for other flowers or objects. See [MODEL_CARD.md](MODEL_CARD.md).
Not for deciding whether a plant is safe to eat or touch.
