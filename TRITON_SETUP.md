# Triton Server Setup for CatVTON-FLUX

This guide explains how to set up and use Triton Inference Server for the CatVTON-FLUX virtual try-on model.

## Overview

Triton Server provides a production-ready inference serving platform with:
- ✅ Scalable request handling
- ✅ GPU optimization
- ✅ Base64 image I/O
- ✅ Standardized API
- ✅ Health checks and metrics

## Architecture

```
Client (HTTP/gRPC) 
    ↓
Triton Server
    ↓
Python Backend (model.py)
    ↓
FLUX Model + LoRA Weights
    ↓
GPU Inference
    ↓
Base64 Results
```

## Prerequisites

1. **Conda environment** (already set up: `catvton-flux`)
2. **Triton Inference Server** (needs to be installed)
3. **CUDA-capable GPU** (40GB+ VRAM recommended)
4. **HuggingFace authentication** (already configured)

## Installation Steps

### 1. Install Triton Server

#### Option A: Using Docker (Recommended)
```bash
docker pull nvcr.io/nvidia/tritonserver:24.01-py3
```

#### Option B: From Source
```bash
# Follow official guide: https://github.com/triton-inference-server/server
```

### 2. Setup Model Repository

The model repository structure is already created:
```
model_repository/
└── flux_tryon/
    ├── config.pbtxt      # Model configuration
    ├── requirements.txt   # Python dependencies
    └── 1/
        └── model.py       # Model implementation
```

### 3. Install Dependencies

Run the setup script:
```bash
./setup_triton.sh
```

Or manually:
```bash
conda activate catvton-flux
pip install tritonclient[all]>=2.34.0
pip install -r model_repository/flux_tryon/requirements.txt
```

## Running Triton Server

### Using Docker
```bash
docker run --gpus all \
  -p 8000:8000 -p 8001:8001 -p 8002:8002 \
  -v $(pwd)/model_repository:/models \
  nvcr.io/nvidia/tritonserver:24.01-py3 \
  tritonserver --model-repository=/models --log-verbose=1
```

### Using Local Installation
```bash
tritonserver --model-repository=model_repository --log-verbose=1
```

The server will start on:
- **HTTP**: `http://localhost:8000`
- **gRPC**: `localhost:8001`
- **Metrics**: `http://localhost:8002/metrics`

## Testing the Server

### 1. Check Server Health
```bash
curl -v http://localhost:8000/v2/health/ready
```

### 2. Run Test Client
```bash
conda activate catvton-flux
python test_client.py
```

This will:
- Load test images from `./example/`
- Send inference request to Triton
- Save results as `triton_tryon_result.png` and `triton_garment_result.png`

## API Usage

### Input Parameters

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `person_image` | string (base64) | Yes | - | Base64 encoded person image |
| `mask_image` | string (base64) | Yes | - | Base64 encoded mask image |
| `garment_image` | string (base64) | Yes | - | Base64 encoded garment image |
| `seed` | int64 | No | 42 | Random seed for generation |
| `steps` | int64 | No | 50 | Number of inference steps |
| `guidance_scale` | float32 | No | 30.0 | Guidance scale |

### Output

| Output | Type | Description |
|--------|------|-------------|
| `tryon_result` | string (base64) | Base64 encoded try-on result image |
| `garment_result` | string (base64) | Base64 encoded garment result image |

### Example HTTP Request

```python
import requests
import base64
import json

# Load images
with open("person.jpg", "rb") as f:
    person_b64 = base64.b64encode(f.read()).decode('utf-8')
with open("mask.png", "rb") as f:
    mask_b64 = base64.b64encode(f.read()).decode('utf-8')
with open("garment.jpg", "rb") as f:
    garment_b64 = base64.b64encode(f.read()).decode('utf-8')

# Prepare request
payload = {
    "inputs": [
        {"name": "person_image", "shape": [1], "datatype": "BYTES", "data": [person_b64]},
        {"name": "mask_image", "shape": [1], "datatype": "BYTES", "data": [mask_b64]},
        {"name": "garment_image", "shape": [1], "datatype": "BYTES", "data": [garment_b64]},
        {"name": "seed", "shape": [1], "datatype": "INT64", "data": [42]},
        {"name": "steps", "shape": [1], "datatype": "INT64", "data": [30]},
        {"name": "guidance_scale", "shape": [1], "datatype": "FP32", "data": [30.0]}
    ],
    "outputs": [
        {"name": "tryon_result"},
        {"name": "garment_result"}
    ]
}

# Send request
response = requests.post(
    "http://localhost:8000/v2/models/flux_tryon/infer",
    json=payload
)

result = response.json()
tryon_b64 = result["outputs"][0]["data"][0]
garment_b64 = result["outputs"][1]["data"][0]

# Decode and save
with open("result.png", "wb") as f:
    f.write(base64.b64decode(tryon_b64))
```

## Model Configuration

The model is configured in `model_repository/flux_tryon/config.pbtxt`:

- **Backend**: Python (custom inference logic)
- **Max Batch Size**: 1 (single inference at a time)
- **Device**: GPU (CUDA)
- **Precision**: bfloat16 (for speed)

## Performance Considerations

1. **First Request**: Slow (model loading, ~30-60 seconds)
2. **Subsequent Requests**: Faster (model cached in memory)
3. **Memory**: Requires ~40GB+ VRAM
4. **Inference Time**: ~10-30 seconds per image (depending on steps)

## Troubleshooting

### Server Won't Start
- Check GPU availability: `nvidia-smi`
- Verify model repository structure
- Check logs: `--log-verbose=1`

### Model Loading Errors
- Verify HuggingFace token is valid
- Check internet connection (for model downloads)
- Ensure enough disk space (~50GB for models)

### Inference Errors
- Check input image formats (must be valid images)
- Verify base64 encoding is correct
- Check GPU memory: `nvidia-smi`

### Client Connection Errors
- Verify server is running: `curl http://localhost:8000/v2/health/ready`
- Check firewall settings
- Verify correct port (8000 for HTTP)

## Production Deployment

For production, consider:
- Using Kubernetes with Triton
- Setting up load balancing
- Implementing request queuing
- Adding authentication/authorization
- Monitoring and logging
- Auto-scaling based on load

## Resources

- [Triton Server Documentation](https://github.com/triton-inference-server/server)
- [Python Backend Guide](https://github.com/triton-inference-server/python_backend)
- [API Documentation](https://github.com/triton-inference-server/server/blob/main/docs/protocol/extension_health.md)

