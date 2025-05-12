import torchxrayvision as xrv
import skimage, torch, torchvision



class DiseaseDetect():
   def __init__(self, image_path: str, vision_model_name: str):
      self.image_path = image_path
      self.vision_model_name = vision_model_name

   def image_process(self):
      img = skimage.io.imread(self.image_path)
      img = xrv.datasets.normalize(img, 255) # convert 8-bit image to [-1024, 1024] range

      if img.ndim == 3:
          img = img.mean(2)  # convert RGB to grayscale
      img = img[None, ...]  # Add channel dimension

      transform = torchvision.transforms.Compose([xrv.datasets.XRayCenterCrop(),xrv.datasets.XRayResizer(224)])

      img = transform(img)
      img = torch.from_numpy(img)
      return img

   def get_output(self):
      processed_img = self.image_process()
      # Load model and process image
      model = xrv.models.DenseNet(weights=self.vision_model_name)
      outputs = model(processed_img[None,...]) # or model.features(img[None,...]) 

      # Print results
      disease_persentage = dict(zip(model.pathologies,outputs[0].detach().numpy()))

      disease_name = max(disease_persentage, key=disease_persentage.get)
          
      return disease_name