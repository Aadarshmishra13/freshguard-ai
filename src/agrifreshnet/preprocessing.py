
from PIL import Image
from torchvision import transforms


def get_inference_transform():
    """
    Reproduces the validation/test preprocessing
    used during AgriFreshNET evaluation.
    """

    return transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor()
    ])


def preprocess_image(image):
    """
    Convert an image into a model-ready tensor.
    """

    if not isinstance(image, Image.Image):
        raise TypeError("Input must be a PIL image.")

    image = image.convert("RGB")

    transform = get_inference_transform()

    tensor = transform(image)

    return tensor.unsqueeze(0)

