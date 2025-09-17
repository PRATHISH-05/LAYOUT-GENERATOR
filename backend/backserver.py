from flask import Flask, request, jsonify
from flask_cors import CORS
import base64
import io
from diffusers import StableDiffusionPipeline
import torch

app = Flask(__name__)
CORS(app)

# Load model (do this once)
pipe = StableDiffusionPipeline.from_pretrained(
    "stabilityai/stable-diffusion-2-1-base"
).to("cuda" if torch.cuda.is_available() else "cpu")

@app.route("/generate_floorplan", methods=["POST"])
def generate_floorplan():
    data = request.get_json()
    squareFeet = data.get("squareFeet")
    rooms = data.get("rooms", [])

    prompt = f"""
    Architectural floor plan, {len(rooms)} rooms, total area {squareFeet} sq ft.
    Rooms: {', '.join(rooms)}.
    Detailed CAD drawing, blueprint, top-down schematic, black and white, professional.
    """

    image = pipe(prompt, guidance_scale=7.5, num_inference_steps=50).images[0]

    # Convert to base64
    buf = io.BytesIO()
    image.save(buf, format="PNG")
    image_base64 = base64.b64encode(buf.getvalue()).decode("utf-8")

    return jsonify({"image": image_base64})

if __name__ == "__main__":
    app.run(port=5000, debug=True)
