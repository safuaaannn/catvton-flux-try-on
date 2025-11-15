# Setup Guide

This guide will help you set up the environment and install all dependencies for CATVTON-FLUX-TRY-ON.

## Prerequisites

- **Conda** (Miniconda or Anaconda)
- **CUDA-capable GPU** with at least 40GB VRAM (80GB recommended)
- **HuggingFace account** with access to FLUX.1-dev model

## Quick Setup

### 1. Create and Activate Environment

The conda environment `catvton-flux` has been created. To activate it:

```bash
conda activate catvton-flux
```

### 2. Install Dependencies

Dependencies are already installed. If you need to reinstall:

```bash
pip install -r requirements.txt
```

### 3. Authenticate with HuggingFace

You need to authenticate with HuggingFace to download the models:

```bash
huggingface-cli login
```

You'll need:
- A HuggingFace token from: https://huggingface.co/settings/tokens
- Accept the FLUX.1-dev model terms at: https://huggingface.co/black-forest-labs/FLUX.1-dev

### 4. Run Setup Script (Optional)

You can run the automated setup script:

```bash
./setup.sh
```

This will:
- Check CUDA availability
- Verify HuggingFace authentication
- Provide usage instructions

## Usage

Once everything is set up, you can run inference:

```bash
conda activate catvton-flux

python tryon_inference_lora.py \
  --image ./example/person/00008_00.jpg \
  --mask ./example/person/00008_00_mask.png \
  --garment ./example/garment/00034_00.jpg \
  --output_tryon result.png \
  --output_garment garment.png \
  --steps 30 \
  --seed 4096
```

## Models

The following models will be downloaded automatically on first run:

1. **xiaozaa/flux1-fill-dev-diffusers** - Official Flux-Fill weights
2. **xiaozaa/catvton-flux-lora-alpha** - Try-on LoRA weights
3. **black-forest-labs/FLUX.1-dev** - Base FLUX model (requires authentication)

**Note:** Model downloads can take time and require significant disk space (~50GB+).

## Troubleshooting

### CUDA Not Available
- Ensure you have NVIDIA drivers installed
- Verify CUDA is properly installed: `nvidia-smi`
- Check PyTorch CUDA support: `python -c "import torch; print(torch.cuda.is_available())"`

### Out of Memory (OOM) Errors
- The model requires at least 40GB VRAM
- Try reducing image size with `--width` and `--height` parameters
- Reduce `--steps` for faster inference (though may affect quality)

### HuggingFace Authentication Issues
- Make sure you've accepted the FLUX.1-dev model terms
- Verify your token has read access
- Try logging out and back in: `huggingface-cli logout && huggingface-cli login`

### Model Download Issues
- Check your internet connection
- Ensure you have enough disk space
- Models are cached in `~/.cache/huggingface/`

## Environment Information

- **Python:** 3.10
- **PyTorch:** 2.4.0
- **CUDA:** 12.1 (via PyTorch)
- **Diffusers:** Latest from GitHub

