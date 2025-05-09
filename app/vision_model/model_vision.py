import torchxrayvision as xrv
import skimage, torch, torchvision
from dotenv import load_dotenv
import os 

load_dotenv()
VISION_MODEL_WIGHT = os.getenv("VISION_MODEL_WEIGHT")
PREDECTION_THRESHOLD = os.getenv("PREDECTION_THRESHOLD")



class XrayModel:
    def __init__(self, image_path: str):
        self.image_path = image_path

    def process_image(self):
      # Prepare the image:
      img = skimage.io.imread(self.image_path)
      img = xrv.datasets.normalize(img, 255) # convert 8-bit image to [-1024, 1024] range

      if img.ndim == 3:
          img = img.mean(2)  # convert RGB to grayscale
      img = img[None, ...]  # Add channel dimension

      transform = torchvision.transforms.Compose([xrv.datasets.XRayCenterCrop(),xrv.datasets.XRayResizer(224)])
      img = transform(img)
      img = torch.from_numpy(img)

      return img
    
    def predict(self):
      img = self.process_image
      # Load model and process image
      model = xrv.models.DenseNet(weights=VISION_MODEL_WIGHT)
      outputs = model(img[None,...]) # or model.features(img[None,...]) 

      # Print results
      disease_percentages = dict(zip(model.pathologies,outputs[0].detach().numpy()))

      desire_percentage = {}
      for disease, perc in disease_percentages.items():
         if perc > PREDECTION_THRESHOLD: 
            desire_percentage[disease] = perc
      
      return desire_percentage