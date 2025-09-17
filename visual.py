import json
import matplotlib.pyplot as plt
from shapely.geometry import Polygon

def plot_floorplan(floorplan, title="Floorplan"):
    fig, ax = plt.subplots(figsize=(8, 6))

    # Draw boundary
    boundary = Polygon(floorplan["boundary"])
    bx, by = boundary.exterior.xy
    ax.plot(bx, by, color="black", linewidth=2)

    # Draw rooms
    for room in floorplan["rooms"]:
        poly = Polygon(room["polygon"])
        x, y = poly.exterior.xy
        ax.fill(x, y, alpha=0.3, color="lightblue")
        ax.plot(x, y, color="blue")

        centroid = poly.centroid
        ax.text(centroid.x, centroid.y, room["name"],
                ha="center", va="center",
                fontsize=9, weight="bold", color="darkred")

    ax.set_aspect("equal")
    ax.set_title(title, fontsize=14, weight="bold")
    plt.show()

def visualize_from_json(json_path, file_name=None):
    with open(json_path, "r") as f:
        data = json.load(f)

    if file_name and file_name in data:
        plot_floorplan(data[file_name], title=file_name)
    else:
        for fname, floorplan in data.items():
            plot_floorplan(floorplan, title=fname)

if __name__ == "__main__":
    visualize_from_json("synthetic_floorplans.json", file_name="example.svg")
