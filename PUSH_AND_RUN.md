# Push Code - Models Load from HuggingFace

## ✅ Current Setup (Already Correct!)

Your code is **already configured** to load models from HuggingFace repositories:

### Models Loaded from HuggingFace:

1. **Base Transformer**: `xiaozaa/flux1-fill-dev-diffusers`
2. **LoRA Weights**: `xiaozaa/catvton-flux-lora-alpha`
3. **Base Pipeline**: `black-forest-labs/FLUX.1-dev`

### How It Works:

When someone pulls your code and runs it:
- ✅ Models download automatically from HuggingFace
- ✅ No model files stored in Git repository
- ✅ Token handled via environment variable (secure)

## 🚀 To Push Your Code

### Step 1: Create Your HuggingFace Space

1. Go to: https://huggingface.co/new-space
2. **Owner**: `safuannn`
3. **Space name**: `catvton-flux-try-on` (or any name)
4. **SDK**: None
5. Click "Create Space"

### Step 2: Push Code

```bash
# Update remote to your space
git remote set-url origin https://safuannn:YOUR_HUGGINGFACE_TOKEN@huggingface.co/spaces/safuannn/catvton-flux-try-on

# Push
git push origin main
```

## 📥 How Users Will Use It

### After Pulling Your Code:

```bash
# 1. Clone/pull your repository
git clone https://huggingface.co/spaces/safuannn/catvton-flux-try-on
cd catvton-flux-try-on

# 2. Set up environment
conda create -n catvton-flux python=3.10
conda activate catvton-flux
pip install -r requirements.txt

# 3. Set HuggingFace token (for FLUX.1-dev access)
export HUGGINGFACE_TOKEN="their_token"

# 4. Run inference
python tryon_inference_lora.py \
  --image ./example/person/00008_00.jpg \
  --mask ./example/person/00008_00_mask.png \
  --garment ./example/garment/00034_00.jpg \
  --output_tryon result.png \
  --output_garment garment.png
```

### What Happens:

1. ✅ Code runs `from_pretrained("xiaozaa/flux1-fill-dev-diffusers")`
2. ✅ HuggingFace automatically downloads models (first time only)
3. ✅ Models cached in `~/.cache/huggingface/`
4. ✅ No model files in your Git repository

## ✅ Verification

Your code already does this correctly:

**tryon_inference_lora.py:**
```python
transformer = FluxTransformer2DModel.from_pretrained(
    "xiaozaa/flux1-fill-dev-diffusers",  # ← Downloads from HuggingFace
    torch_dtype=torch.bfloat16
)
```

**model.py (Triton):**
```python
self.transformer = FluxTransformer2DModel.from_pretrained(
    "xiaozaa/flux1-fill-dev-diffusers",  # ← Downloads from HuggingFace
    torch_dtype=torch.bfloat16,
    token=self.hf_token
)
```

## 📋 Summary

- ✅ **Code**: Push to Git (no model files)
- ✅ **Models**: Load from HuggingFace automatically
- ✅ **Users**: Pull code, set token, run - models download automatically
- ✅ **Secure**: Token via environment variable

**You're all set! Just push the code.**

