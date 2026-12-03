import cv2
import numpy as np
from PIL import Image, ImageOps
from transformers import pipeline

img = Image.open("data/images/lagman90_1.jpg")
img = ImageOps.exif_transpose(img)
pipe = pipeline(task="depth-estimation", model="depth-anything/Depth-Anything-V2-Small-hf", device=0)
result = pipe(img)
depth_map = result["depth"]
numbers = result["predicted_depth"].squeeze().cpu().numpy()
numbers = cv2.resize(numbers, (img.width, img.height), interpolation=cv2.INTER_LINEAR)
overlay = np.array(img).copy()
h, w = numbers.shape
table_mask = np.zeros((h, w), dtype=bool)
table_mask[0:int(0.12*h), 0:int(0.41*w)] = True
table_mask[int(0.12*h):int(0.33*h), :] = True
table_mask[int(0.33*h):int(0.85*h), int(0.99*w):] = True
table_mask[int(0.33*h):int(0.45*h), int(0.64*w):] = True
table_mask[int(0.45*h):int(0.85*h), int(0.68*w):int(0.71*w)] = True
table_mask[int(0.45*h):int(0.50*h), int(0.71*w):] = True
table_mask[int(0.64*h):int(0.85*h), int(0.71*w):] = True
table_mask[int(0.85*h):int(0.895*h), :] = True
ys, xs = np.nonzero(table_mask)
zs = numbers[table_mask]
xs, ys, zs = xs[::20], ys[::20], zs[::20]
A = np.column_stack([xs, ys, np.ones_like(xs)])
coef, _, = np.linalg.lstsq(A, zs, rcond=None)[:2]
a, b, c = coef
predicted = A @ coef
ostatok = zs - predicted
arif = np.mean(ostatok)
std = np.std(ostatok)
X, Y = np.meshgrid(np.arange(w), np.arange(h))
plane = a * X + b * Y + c
height_map = numbers - plane
print(height_map.min(), height_map.max(), height_map.mean(), height_map.std())
lo, hi = np.percentile(height_map, [1, 99])
clipped = np.clip(height_map, lo, hi)
normalized = (clipped - lo) / (hi - lo)
cv2.imwrite("outputs/map_results/height_map.png", (normalized* 255).astype(np.uint8))
cv2.imwrite("outputs/map_results/mask_check.png", table_mask.astype(np.uint8) * 255)
