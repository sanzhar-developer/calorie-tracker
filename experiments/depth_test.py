from transformers import pipeline
from pathlib import Path

images = Path("data/images")
all_images = [f for f in images.glob("*.jpg") if f.is_file()]
pipe = pipeline(task="depth-estimation", model="depth-anything/Depth-Anything-V2-Small-hf", device=0)
for image_path in all_images:
    output_path = Path("outputs") / f"{image_path.stem}.png"
    result = pipe(str(image_path))
    depth_map = result["depth"]
    numbers = result["predicted_depth"]
    print(numbers.shape, numbers.max().item(), numbers.min().item())
    depth_map.save(str(output_path))