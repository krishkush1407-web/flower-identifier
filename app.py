# app.py - a stand-alone version you can run on your laptop or host online
import json
import numpy as np
import tensorflow as tf
import gradio as gr

IMG_SIZE = (224, 224)
THRESHOLD = 0.70   # set from your threshold table

model = tf.keras.models.load_model("flower_model.keras")
with open("class_names.json") as f:
    class_names = json.load(f)

def classify(img):
    if img is None:
        return {}, "Please upload a photo."
    x = tf.image.resize(np.array(img, dtype="float32"), IMG_SIZE)[None, ...]
    p = model.predict(x, verbose=0)[0]
    scores = {c: float(v) for c, v in zip(class_names, p)}
    best = max(scores, key=scores.get)
    msg = (f"Best match: **{best}** ({scores[best]:.0%} confident)."
           if scores[best] >= THRESHOLD else
           "**Not sure.** This may not be one of the 5 flowers I know "
           "(daisy, dandelion, rose, sunflower, tulip). Try a clear close-up.")
    return scores, msg

gr.Interface(
    fn=classify,
    inputs=gr.Image(type="pil", image_mode="RGB", label="Upload a flower photo"),
    outputs=[gr.Label(num_top_classes=3), gr.Markdown()],
    title="Flower Identifier",
    description="Recognises daisy, dandelion, rose, sunflower and tulip. "
                "Not for deciding whether a plant is safe to eat or touch.",
).launch()
