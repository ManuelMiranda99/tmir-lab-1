import cv2
import matplotlib.pyplot as plt
from src.image_processing import mean_gray_scale

def show_histogram(image):
  b, g, r = cv2.split(image)
  gray = mean_gray_scale(image)

  channels = [
    ("Azul",  b.flatten(),  "blue"),
    ("Verde", g.flatten(),  "green"),
    ("Rojo",  r.flatten(),  "red"),
    ("Grises", gray.flatten(), "gray"),
  ]

  fig, axes = plt.subplots(2, 2, figsize=(12, 8))
  axes = axes.flatten()

  for ax, (name, data, color) in zip(axes, channels):
    mean = data.mean()
    ax.hist(data, bins=256, range=(0, 256), color=color, alpha=0.8)
    ax.axvline(mean, color="black", linestyle="--", linewidth=1.5, label=f"Media = {mean:.2f}")
    ax.set_title(f"Histograma - {name}")
    ax.set_xlabel("Intensidad")
    ax.set_ylabel("Frecuencia")
    ax.legend()

  plt.show()

def show_image(ax, image, title = ""):
  if image.ndim == 3:
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

  ax.imshow(image)
  ax.set_title(title)
  ax.axis("off")