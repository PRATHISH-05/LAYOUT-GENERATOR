# import os
# import json
# import xml.etree.ElementTree as ET

# def parse_svg(svg_file):
#     """
#     Parse SVG to extract boundary + rooms from <polygon>, <rect>, <path>.
#     """
#     tree = ET.parse(svg_file)
#     root = tree.getroot()

#     ns = {"svg": "http://www.w3.org/2000/svg"}
#     floorplan = {"rooms": [], "boundary": []}

#     # --- Handle <polygon> ---
#     for poly in root.findall(".//svg:polygon", ns):
#         points = poly.attrib.get("points", "").strip()
#         if not points:
#             continue
#         coords = [tuple(map(float, p.split(","))) for p in points.split()]
#         if not floorplan["boundary"]:
#             floorplan["boundary"] = coords
#         else:
#             floorplan["rooms"].append({"name": "Unknown", "polygon": coords})

#     # --- Handle <rect> ---
#     for rect in root.findall(".//svg:rect", ns):
#         x, y = float(rect.attrib.get("x", 0)), float(rect.attrib.get("y", 0))
#         w, h = float(rect.attrib.get("width", 0)), float(rect.attrib.get("height", 0))
#         coords = [(x, y), (x+w, y), (x+w, y+h), (x, y+h)]
#         if not floorplan["boundary"]:
#             floorplan["boundary"] = coords
#         else:
#             floorplan["rooms"].append({"name": "Unknown", "polygon": coords})

#     # --- Handle <path> (very simple: only 'M ... L ... Z') ---
#     for path in root.findall(".//svg:path", ns):
#         d = path.attrib.get("d", "").strip()
#         if d.startswith("M") and "L" in d:
#             parts = d.replace("M", "").replace("Z", "").split("L")
#             coords = [tuple(map(float, p.strip().split())) for p in parts if p.strip()]
#             if len(coords) > 2:
#                 if not floorplan["boundary"]:
#                     floorplan["boundary"] = coords
#                 else:
#                     floorplan["rooms"].append({"name": "Unknown", "polygon": coords})

#     # --- Handle <text> for room names ---
#     texts = []
#     for text in root.findall(".//svg:text", ns):
#         txt = "".join(text.itertext()).strip()
#         x, y = float(text.attrib.get("x", 0)), float(text.attrib.get("y", 0))
#         texts.append((txt, (x, y)))

#     # Assign names (basic: last parsed room → last parsed text)
#     for i, room in enumerate(floorplan["rooms"]):
#         if i < len(texts):
#             room["name"] = texts[i][0]

#     return floorplan

# def process_svg_folder(svg_folder, output_json="floorplan_data.json"):
#     data = {}
#     for file in os.listdir(svg_folder):
#         if file.endswith(".svg"):
#             svg_path = os.path.join(svg_folder, file)
#             floorplan = parse_svg(svg_path)
#             data[file] = floorplan

#     with open(output_json, "w") as f:
#         json.dump(data, f, indent=2)

#     print(f"✅ Saved parsed floorplans to {output_json}")

# if __name__ == "__main__":
#     process_svg_folder("D:\PROJECTS\Floorplan\processed_data\svgs")
import json
import random

def generate_random_floorplan(num_rooms=4, width=100, height=80):
    """
    Generate a simple rectangular floorplan with random rooms.
    """
    floorplan = {
        "boundary": [(0,0), (width,0), (width,height), (0,height)],
        "rooms": []
    }

    room_names = ["Living Room", "Kitchen", "Bedroom", "Bathroom", "Hall", "Dining", "Study"]

    x_split = sorted(random.sample(range(20, width-20), k=num_rooms-1))
    x_split = [0] + x_split + [width]

    y_split = [0, height]  # keep 1D partition for simplicity

    for i in range(len(x_split)-1):
        room_w = x_split[i+1] - x_split[i]
        room_h = height
        coords = [
            (x_split[i], 0),
            (x_split[i+1], 0),
            (x_split[i+1], room_h),
            (x_split[i], room_h)
        ]
        floorplan["rooms"].append({
            "name": random.choice(room_names),
            "polygon": coords
        })

    return floorplan

def generate_dataset(n=5, output_json="synthetic_floorplans.json"):
    data = {}
    for i in range(n):
        floorplan = generate_random_floorplan(num_rooms=random.randint(3,6))
        data[f"synthetic_{i+1}"] = floorplan

    with open(output_json, "w") as f:
        json.dump(data, f, indent=2)

    print(f"✅ Generated {n} synthetic floorplans → {output_json}")

if __name__ == "__main__":
    generate_dataset(5)
