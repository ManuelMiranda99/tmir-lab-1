import cv2
import numpy as np
from src.constants import COLOR_MAP

def filter_channels(image, color):
  if image is None:
    raise ValueError("Image is None")

  if color not in COLOR_MAP:
    raise ValueError(f"Not supported color: {color}")

  active_colors = COLOR_MAP[color]

  b, g, r = cv2.split(image)
  channels = [b, g, r]

  output = []
  for idx, c in enumerate(channels):
    if idx not in active_colors:
      output.append(np.zeros_like(c))
    else:
      output.append(c)

  return cv2.merge(output)

def rebuild_image(blue_img, green_img, red_img):
  return cv2.merge([
    blue_img[..., 0],
    green_img[..., 0],
    red_img[..., 0]
  ])

def generate_3dgray(image):
  if image is None:
    raise ValueError("Image is None")

  channels = cv2.split(image)

  return tuple(
    cv2.merge([c, c, c])
    for c in channels
  )

def mean_gray_scale(image):
  image_f = image.astype(np.float32)
  b, g, r = image_f[:, :, 0], image_f[:, :, 1], image_f[:, :, 2]
  gray = (b + g + r) / 3.0
  return gray.astype(np.uint8)

def weighted_grayscale(image, weights):
  weights = np.asarray(weights, dtype=np.float32)
  image = image.astype(np.float32)

  gray = np.sum(image * weights, axis=2)

  return np.clip(gray, 0, 255).astype(np.uint8)