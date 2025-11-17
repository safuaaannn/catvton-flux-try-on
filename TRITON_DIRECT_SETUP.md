# Triton Server Direct Setup (No Docker)

This guide shows how to run Triton Server directly on Vast AI without Docker.

## 🚀 Quick Setup

### Step 1: Install Triton Server

```bash
# Run setup script
chmod +x setup_triton_direct.sh
./setup_triton_direct.sh
```

### Step 2: Start Triton Server

```bash
# Set environment variables
export TRITON_SERVER_PATH=/workspace/tritonserver
export PATH="$TRITON_SERVER_PATH/bin:$PATH"
export HUGGINGFACE_TOKEN="YOUR_HUGGINGFACE_TOKEN"

# Start server
cd /workspace/catvton-flux-try-on
$TRITON_SERVER_PATH/bin/tritonserver \
    --model-repository=model_repository \
    --log-verbose=1 \
    --strict-model-config=false
```

### Step 3: Test

```bash
# In another terminal
conda activate catvton-flux
python test_client.py
```

## 📋 API Endpoints

- **HTTP**: `http://localhost:8000`
- **gRPC**: `localhost:8001`
- **Metrics**: `http://localhost:8002/metrics`
- **Health**: `http://localhost:8000/v2/health/ready`

## 🔧 Configuration

The model repository is already set up:
- `model_repository/flux_tryon/config.pbtxt` - Configuration
- `model_repository/flux_tryon/1/model.py` - Python backend
- `model_repository/flux_tryon/requirements.txt` - Dependencies

## ⚠️ Notes

- First request will be slow (model loading, ~30-60 seconds)
- Requires ~40GB+ VRAM
- Models download from HuggingFace automatically
- Token must be set via `HUGGINGFACE_TOKEN` environment variable

