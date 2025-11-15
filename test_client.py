import tritonclient.http as httpclient
import base64
import json
from PIL import Image
import io
import numpy as np

def image_to_base64(image_path):
    """Convert image file to base64 string"""
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

def base64_to_image(base64_string, output_path):
    """Convert base64 string to image file"""
    image_data = base64.b64decode(base64_string)
    with open(output_path, "wb") as f:
        f.write(image_data)

def test_triton_server():
    # Initialize client
    client = httpclient.InferenceServerClient(url="localhost:8000")
    
    # Convert test images to base64
    person_b64 = image_to_base64("./example/person/00008_00.jpg")
    mask_b64 = image_to_base64("./example/person/00008_00_mask.png") 
    garment_b64 = image_to_base64("./example/garment/00034_00.jpg")
    
    # Prepare inputs
    inputs = [
        httpclient.InferInput("person_image", [1], "BYTES"),
        httpclient.InferInput("mask_image", [1], "BYTES"),
        httpclient.InferInput("garment_image", [1], "BYTES"),
        httpclient.InferInput("seed", [1], "INT64"),
        httpclient.InferInput("steps", [1], "INT64"),
        httpclient.InferInput("guidance_scale", [1], "FP32")
    ]
    
    # Set input data
    inputs[0].set_data_from_numpy(np.array([person_b64.encode('utf-8')], dtype=object))
    inputs[1].set_data_from_numpy(np.array([mask_b64.encode('utf-8')], dtype=object))
    inputs[2].set_data_from_numpy(np.array([garment_b64.encode('utf-8')], dtype=object))
    inputs[3].set_data_from_numpy(np.array([42], dtype=np.int64))  # seed
    inputs[4].set_data_from_numpy(np.array([30], dtype=np.int64))  # steps
    inputs[5].set_data_from_numpy(np.array([30.0], dtype=np.float32))  # guidance_scale
    
    # Prepare outputs
    outputs = [
        httpclient.InferRequestedOutput("tryon_result"),
        httpclient.InferRequestedOutput("garment_result")
    ]
    
    # Send request
    print("🚀 Sending inference request to Triton Server...")
    response = client.infer(
        model_name="flux_tryon",
        inputs=inputs,
        outputs=outputs
    )
    
    # Get results
    tryon_b64 = response.as_numpy("tryon_result")[0].decode('utf-8')
    garment_b64 = response.as_numpy("garment_result")[0].decode('utf-8')
    
    # Save results
    base64_to_image(tryon_b64, "triton_tryon_result.png")
    base64_to_image(garment_b64, "triton_garment_result.png")
    
    print("✅ Inference completed successfully!")
    print("📁 Try-on result saved as: triton_tryon_result.png")
    print("📁 Garment result saved as: triton_garment_result.png")

if __name__ == "__main__":
    test_triton_server()

