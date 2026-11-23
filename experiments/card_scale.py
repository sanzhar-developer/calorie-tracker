import cv2
import numpy as np
from pathlib import Path

images = Path("data/images/")
result_path = Path("outputs/card_results")
for image_path in images.glob("lagman45*.jpg"):
    image = cv2.imread(str(image_path))
    output = image.copy()
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    ret, thresh = cv2.threshold(gray_image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    print("Найденный порог: ", ret)
    contours, hierarchy = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for contour in contours:
        area = cv2.contourArea(contour)
        if area > 50000:
            box = cv2.minAreaRect(contour)
            (cx, cy), (w, h), angle = box
            long_side = max(w, h)
            short_side = min(w, h)
            aspect_ratio = long_side / short_side if short_side != 0 else 0
            rect = area / (w * h) if (w * h) != 0 else 0
            if 1.4274 < aspect_ratio < 2.5446 and rect > 0.8:
                px_per_cm_long = long_side / 8.56
                px_per_cm_short = short_side / 5.398
                box_ready = cv2.boxPoints(box)
                box_ready = box_ready.astype(int)
                print(f"Контур с площадью {area} найден. Центр: ({cx}, {cy}), Соотношение сторон: {aspect_ratio}, Прямоугольность: {rect}, Пикселей на см (длина): {px_per_cm_long}, Пикселей на см (ширина): {px_per_cm_short}")
                cv2.drawContours(output, [box_ready], 0, (0, 255, 0), 2)
    cv2.imwrite(str(result_path / f"{image_path.stem}_{int(ret)}.jpg"), output)
    # cv2.imwrite(str(result_path / f"{image_path.stem}_{int(ret)}.jpg"), thresh)
