import json
from pathlib import Path

# MVTec Screws annotation file
annotation_path = Path("v1.1") / "mvtec_screws.json"

if not annotation_path.exists():
    raise FileNotFoundError(
        f"Annotation file not found: {annotation_path}\n"
        "Check that the MVTec Screws dataset is extracted into the v1.1 folder."
    )

with annotation_path.open("r", encoding="utf-8") as file:
    data = json.load(file)

print("Dataset loaded successfully!")
print(f"Images: {len(data.get('images', []))}")
print(f"Annotations: {len(data.get('annotations', []))}")
print(f"Categories: {len(data.get('categories', []))}")

if data.get("images"):
    print("\nFirst image:")
    print(data["images"][0])

if data.get("annotations"):
    print("\nFirst annotation:")
    print(data["annotations"][0])

if data.get("categories"):
    print("\nFirst category:")
    print(data["categories"][0])
