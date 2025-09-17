from flask import Flask, request, jsonify
from flask_cors import CORS
import os
from dotenv import load_dotenv
import base64
import requests

# Load .env file
load_dotenv()

app = Flask(__name__)
CORS(app)

STABILITY_API_KEY = os.getenv("STABILITY_API_KEY")

@app.route("/generate_layout", methods=["POST"])
def generate_layout():
    try:
        data = request.get_json()
        squareFeet = data.get("squareFeet")
        bhk = data.get("bhk")
        floors = data.get("floors")
        extraRooms = data.get("extraRooms", [])
        layoutStyle = data.get("layoutStyle", "detailed")

        if not squareFeet or not bhk or not floors:
            return jsonify({"error": "Missing required fields"}), 400

        # Build text prompt for AI
        # prompt = f"""
        # Architectural floor plan of a {bhk} BHK, {floors}-floor house with {squareFeet} sq ft.
        # Include rooms: hall, kitchen, bedrooms, bathrooms, {', '.join(extraRooms)}.
        # Style: {layoutStyle}, schematic architectural drawing, clean lines, high quality.
        # """
        prompt=f"""Architectural floor plan of a {bhk} BHK, {floors}-floor house with {squareFeet} sq ft. 
Include rooms: hall, kitchen, bedrooms, bathrooms{extraRooms}.  

Requirements:
- CAD-style architectural drawing, top-down blueprint view.
- Schematic layout with clean, straight lines.
- Clearly labeled rooms in English text.
- Show walls,windows, and approximate proportions.
- Black-and-white line drawing, minimal shading.
- High resolution, technical style, suitable for floorplan or CAD drafting.
- Style: {layoutStyle}.

"""

        # Stability AI API call
        url = "https://api.stability.ai/v2beta/stable-image/generate/core"
        headers = {
    "Authorization": f"Bearer {STABILITY_API_KEY}",
    "Accept": "image/*"   # ✅ FIXED
}

        files = {
            "prompt": (None, prompt),
            "output_format": (None, "png")
        }

        print("🔹 Sending request to Stability API...")
        print("Prompt:", prompt)

        response = requests.post(url, headers=headers, files=files)

        print("Response status:", response.status_code)

        if response.status_code != 200:
            print("Error response:", response.text)
            return jsonify({"error": f"Image generation failed: {response.text}"}), 500

        # Convert binary response to base64
        image_base64 = base64.b64encode(response.content).decode("utf-8")

        return jsonify({
            "images": [
                {"floor": 1, "image_data": image_base64}
            ]
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
