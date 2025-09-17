import os
import shutil

def separate_files(dataset_dir, output_dir):
    """
    Separates PNG and SVG files into two folders.

    Args:
        dataset_dir (str): Path to FloorPlanCAD dataset (e.g., "FloorPlanCAD/train")
        output_dir (str): Output base directory (will create 'images/' and 'svgs/')
    """
    images_dir = os.path.join(output_dir, "images")
    svgs_dir = os.path.join(output_dir, "svgs")

    # Make directories if not exist
    os.makedirs(images_dir, exist_ok=True)
    os.makedirs(svgs_dir, exist_ok=True)

    # Iterate over dataset files
    for root, _, files in os.walk(dataset_dir):
        for file in files:
            filepath = os.path.join(root, file)
            if file.lower().endswith(".png"):
                shutil.copy(filepath, os.path.join(images_dir, file))
            elif file.lower().endswith(".svg"):
                shutil.copy(filepath, os.path.join(svgs_dir, file))

    print(f"✅ Separated files into:\n - {images_dir}\n - {svgs_dir}")

if __name__ == "__main__":
    dataset_dir = "D:\PROJECTS\Floorplan\dataset"   # change this to your dataset folder
    output_dir = "processed_data"
    separate_files(dataset_dir, output_dir)
