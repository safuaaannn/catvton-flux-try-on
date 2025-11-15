#!/bin/bash

set -e

echo "🚀 Setting up Triton Server for CatVTON-FLUX"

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

# Install tritonclient
echo ""
echo "Installing Triton client libraries..."
pip install tritonclient[all]>=2.34.0

# Verify model repository structure
echo ""
echo "Verifying model repository structure..."
if [ ! -d "model_repository/flux_tryon/1" ]; then
    echo "Error: Model repository structure not found!"
    echo "Expected: model_repository/flux_tryon/1/"
    exit 1
fi

if [ ! -f "model_repository/flux_tryon/config.pbtxt" ]; then
    echo "Error: config.pbtxt not found!"
    exit 1
fi

if [ ! -f "model_repository/flux_tryon/1/model.py" ]; then
    echo "Error: model.py not found!"
    exit 1
fi

echo "✅ Model repository structure verified!"

# Install Python dependencies for the model
echo ""
echo "Installing model dependencies..."
pip install -r model_repository/flux_tryon/requirements.txt

echo ""
echo "=========================================="
echo "✅ Setup complete!"
echo "=========================================="
echo ""
echo "📁 Model repository: model_repository/flux_tryon"
echo ""
echo "🎯 To start Triton Server:"
echo "   tritonserver --model-repository=model_repository --log-verbose=1"
echo ""
echo "📝 Note: You need to install Triton Server separately."
echo "   See: https://github.com/triton-inference-server/server"
echo ""
echo "🧪 To test the server (after starting):"
echo "   python test_client.py"
echo ""

