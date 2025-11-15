# Quick Start: Triton Server for CatVTON-FLUX

## ✅ What's Been Set Up

All Triton Server files have been created:

```
model_repository/
└── flux_tryon/
    ├── config.pbtxt          # Model configuration
    ├── requirements.txt       # Python dependencies
    └── 1/
        └── model.py          # Model implementation

test_client.py                # Test client script
setup_triton.sh               # Setup script
TRITON_SETUP.md              # Full documentation
```

## 🚀 Quick Start (3 Steps)

### Step 1: Install Triton Client
```bash
conda activate catvton-flux
./setup_triton.sh
```

### Step 2: Start Triton Server

**Option A: Using Docker (Easiest)**
```bash
docker run --gpus all \
  -p 8000:8000 -p 8001:8001 -p 8002:8002 \
  -v $(pwd)/model_repository:/models \
  nvcr.io/nvidia/tritonserver:24.01-py3 \
  tritonserver --model-repository=/models --log-verbose=1
```

**Option B: Local Installation**
```bash
# Install Triton Server first, then:
tritonserver --model-repository=model_repository --log-verbose=1
```

### Step 3: Test It
```bash
conda activate catvton-flux
python test_client.py
```

## 📋 What You Get

- ✅ **Base64 I/O**: Send/receive images as base64 strings
- ✅ **GPU Optimized**: Automatic GPU memory management
- ✅ **Production Ready**: Health checks, metrics, logging
- ✅ **Scalable**: Handle multiple requests efficiently
- ✅ **Standard API**: HTTP/gRPC endpoints

## 🔧 Configuration

The model is pre-configured with:
- HuggingFace token: Already set in `config.pbtxt`
- Input size: 576x768 (default)
- Precision: bfloat16 (for speed)
- Device: GPU (CUDA)

## 📝 API Endpoints

- **Health Check**: `http://localhost:8000/v2/health/ready`
- **Inference**: `http://localhost:8000/v2/models/flux_tryon/infer`
- **Metrics**: `http://localhost:8002/metrics`

## 🐛 Troubleshooting

**Server won't start?**
- Check GPU: `nvidia-smi`
- Verify model files exist
- Check logs for errors

**Model loading fails?**
- Verify HuggingFace token is valid
- Check internet connection
- Ensure 40GB+ VRAM available

**Client can't connect?**
- Verify server is running: `curl http://localhost:8000/v2/health/ready`
- Check port 8000 is not blocked

## 📚 Full Documentation

See `TRITON_SETUP.md` for complete details.

