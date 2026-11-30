import torch
import torch.nn.functional as F

from PIL import Image

from .model import load_agrifreshnet
from .preprocessing import preprocess_image


FRESHNESS_LABELS = {
    "Fresh": "Fresh",
    "Semi-Fresh": "Nearing Spoilage",
    "Rotten": "Spoiled"
}


def predict_image(image, checkpoint_path):
    """
    Predict food type and freshness from an uploaded image.
    """

    device = torch.device("cpu")

    model, class_to_idx = load_agrifreshnet(
        checkpoint_path,
        device=device
    )

    idx_to_class = {
        index: label
        for label, index in class_to_idx.items()
    }

    image_tensor = preprocess_image(image).to(device)

    with torch.no_grad():
        outputs = model(image_tensor)
        probabilities = F.softmax(outputs, dim=1)

    confidence, predicted_index = torch.max(
        probabilities, dim=1
    )

    predicted_class = idx_to_class[predicted_index.item()]

    food_type, freshness_stage = predicted_class.split("__")

    return {
        "food_type": food_type,
        "freshness_stage": FRESHNESS_LABELS[freshness_stage],
        "original_label": freshness_stage,
        "confidence": round(confidence.item() * 100, 2)
    }
