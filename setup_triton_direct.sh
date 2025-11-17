#!/bin/bash

echo "🚀 Setting up Triton Server WITHOUT Docker"

# Update system
apt update && apt upgrade -y
apt install -y wget git vim build-essential libb64-dev

# Install Miniconda (if not already installed)
if ! command -v conda &> /dev/null; then
    wget https://repo.anaconda.com/miniconda/Miniconda3-latest-Linux-x86_64.sh
    bash Miniconda3-latest-Linux-x86_64.sh -b
    export PATH="$HOME/miniconda3/bin:$PATH"
fi

# Create environment
conda create -n triton python=3.10 -y || true
source "$(conda info --base)/etc/profile.d/conda.sh"
conda activate triton

# Install PyTorch with CUDA 12.1
pip install torch==2.4.0 torchvision==0.19.0 --index-url https://download.pytorch.org/whl/cu121

# Download Triton Server (Linux version)
cd /workspace
wget https://github.com/triton-inference-server/server/releases/download/v2.41.0/tritonserver2.41.0-jetpack5.1.1.tgz
tar -xzf tritonserver2.41.0-jetpack5.1.1.tgz
export TRITON_SERVER_PATH=$(pwd)/tritonserver
export PATH="$TRITON_SERVER_PATH/bin:$PATH"

# Install Python backend dependencies
pip install tritonclient[all]
pip install diffusers transformers accelerate peft huggingface-hub torchvision pillow numpy

echo "✅ Triton setup complete!"
echo "🎯 Next: Start Triton Server with:"
echo "   $TRITON_SERVER_PATH/bin/tritonserver --model-repository=model_repository --log-verbose=1"

