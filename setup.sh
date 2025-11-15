#!/bin/bash
# Setup script for CATVTON-FLUX-TRY-ON

set -e

echo "=========================================="
echo "CATVTON-FLUX-TRY-ON Setup Script"
echo "=========================================="

# Check if conda is available
if ! command -v conda &> /dev/null; then
    echo "Error: conda is not installed or not in PATH"
    exit 1
fi

# Activate conda environment
echo ""
echo "Activating conda environment 'catvton-flux'..."
source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate catvton-flux

# Check if environment exists
if [ $? -ne 0 ]; then
    echo "Error: conda environment 'catvton-flux' not found."
    echo "Please run: conda create -n catvton-flux python=3.10 -y"
    exit 1
fi

# Check CUDA
echo ""
echo "Checking CUDA availability..."
python -c "import torch; print(f'CUDA available: {torch.cuda.is_available()}'); print(f'CUDA device: {torch.cuda.get_device_name(0)}') if torch.cuda.is_available() else print('Warning: CUDA not available. GPU acceleration will not work.')"

# Check HuggingFace login
echo ""
echo "Checking HuggingFace authentication..."
if hf auth whoami &> /dev/null || huggingface-cli whoami &> /dev/null; then
    echo "✓ HuggingFace is authenticated"
    hf auth whoami 2>/dev/null || huggingface-cli whoami 2>/dev/null || true
else
    echo "⚠ HuggingFace is not authenticated"
    echo ""
    echo "To authenticate, run:"
    echo "  huggingface-cli login"
    echo ""
    echo "You'll need a HuggingFace token from: https://huggingface.co/settings/tokens"
    echo "You also need to accept the FLUX.1-dev model terms at: https://huggingface.co/black-forest-labs/FLUX.1-dev"
    echo ""
    read -p "Do you want to login now? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        huggingface-cli login
    fi
fi

echo ""
echo "=========================================="
echo "Setup complete!"
echo "=========================================="
echo ""
echo "To use the environment, run:"
echo "  conda activate catvton-flux"
echo ""
echo "To run inference:"
echo "  python tryon_inference_lora.py \\"
echo "    --image ./example/person/00008_00.jpg \\"
echo "    --mask ./example/person/00008_00_mask.png \\"
echo "    --garment ./example/garment/00034_00.jpg \\"
echo "    --output_tryon result.png \\"
echo "    --output_garment garment.png"
echo ""
echo "Note: Models will be downloaded automatically on first run."
echo "      This may take some time and requires ~40GB+ VRAM."
echo ""

