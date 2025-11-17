import triton_python_backend_utils as pb_utils
import torch
import base64
import json
import io
import gc
import numpy as np
from diffusers.utils import load_image
from diffusers import FluxFillPipeline, FluxTransformer2DModel
from torchvision import transforms
from PIL import Image
import logging
import time
import os

class TritonPythonModel:
    def initialize(self, args):
        self.logger = logging.getLogger(__name__)
        self.model_config = json.loads(args['model_config'])
        
        # Get HuggingFace token from environment
        self.hf_token = os.getenv("HUGGINGFACE_TOKEN", "")
        if not self.hf_token:
            self.logger.warning("HUGGINGFACE_TOKEN not set. Some models may require authentication.")
        
        # Configuration
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.loaded = False
        
        self.logger.info("🚀 Initializing CatVTON Triton Model...")
        
    def load_model(self):
        """Load the model with memory optimizations"""
        if self.loaded:
            return
            
        try:
            start_time = time.time()
            
            # Clear GPU memory first
            self.cleanup_memory()
            
            self.logger.info("📥 Loading Flux transformer...")
            self.transformer = FluxTransformer2DModel.from_pretrained(
                "xiaozaa/flux1-fill-dev-diffusers",
                torch_dtype=torch.bfloat16,
                use_safetensors=True,
                low_cpu_mem_usage=True,
                token=self.hf_token if self.hf_token else None
            )
            
            self.logger.info("📥 Loading LoRA weights...")
            state_dict, network_alphas = FluxFillPipeline.lora_state_dict(
                pretrained_model_name_or_path_or_dict="xiaozaa/catvton-flux-lora-alpha",
                weight_name="pytorch_lora_weights.safetensors",
                return_alphas=True,
                token=self.hf_token if self.hf_token else None
            )
            
            # Validate LoRA format
            is_correct_format = all("lora" in key or "dora_scale" in key for key in state_dict.keys())
            if not is_correct_format:
                raise ValueError("Invalid LoRA checkpoint.")
            
            FluxFillPipeline.load_lora_into_transformer(
                state_dict=state_dict,
                network_alphas=network_alphas,
                transformer=self.transformer,
            )
            
            self.logger.info("🎯 Creating pipeline...")
            self.pipe = FluxFillPipeline.from_pretrained(
                "black-forest-labs/FLUX.1-dev",
                transformer=self.transformer,
                torch_dtype=torch.bfloat16,
                use_safetensors=True,
                token=self.hf_token if self.hf_token else None
            ).to(self.device)
            
            # Enable memory optimizations
            self.pipe.enable_memory_efficient_attention()
            self.pipe.transformer.to(torch.bfloat16)
            
            self.loaded = True
            load_time = time.time() - start_time
            self.logger.info(f"✅ Model loaded successfully in {load_time:.2f}s")
            
        except Exception as e:
            self.logger.error(f"❌ Error loading model: {str(e)}")
            raise e
    
    def cleanup_memory(self):
        """Clear GPU memory"""
        if torch.cuda.is_available():
            torch.cuda.empty_cache()
            torch.cuda.synchronize()
        gc.collect()
    
    def base64_to_pil(self, base64_string):
        """Convert base64 string to PIL Image"""
        if base64_string.startswith('b64:'):
            base64_string = base64_string[4:]
        image_data = base64.b64decode(base64_string)
        image = Image.open(io.BytesIO(image_data))
        return image.convert("RGB")
    
    def pil_to_base64(self, pil_image):
        """Convert PIL Image to base64 string"""
        buffered = io.BytesIO()
        pil_image.save(buffered, format="PNG")
        return base64.b64encode(buffered.getvalue()).decode('utf-8')
    
    def execute(self, requests):
        responses = []
        
        for request in requests:
            try:
                # Load model on first request
                if not self.loaded:
                    self.load_model()
                
                # Get input tensors
                person_b64 = pb_utils.get_input_tensor_by_name(request, "person_image").as_numpy()[0].decode('utf-8')
                mask_b64 = pb_utils.get_input_tensor_by_name(request, "mask_image").as_numpy()[0].decode('utf-8')
                garment_b64 = pb_utils.get_input_tensor_by_name(request, "garment_image").as_numpy()[0].decode('utf-8')
                
                # Get optional parameters
                seed_tensor = pb_utils.get_input_tensor_by_name(request, "seed")
                steps_tensor = pb_utils.get_input_tensor_by_name(request, "steps")
                guidance_tensor = pb_utils.get_input_tensor_by_name(request, "guidance_scale")
                width_tensor = pb_utils.get_input_tensor_by_name(request, "width")
                height_tensor = pb_utils.get_input_tensor_by_name(request, "height")
                
                # Set parameters with defaults
                seed = int(seed_tensor.as_numpy()[0]) if seed_tensor is not None else 42
                steps = int(steps_tensor.as_numpy()[0]) if steps_tensor is not None else 30
                guidance_scale = float(guidance_tensor.as_numpy()[0]) if guidance_tensor is not None else 20.0
                width = int(width_tensor.as_numpy()[0]) if width_tensor is not None else 576
                height = int(height_tensor.as_numpy()[0]) if height_tensor is not None else 768
                
                size = (width, height)
                
                self.logger.info(f"🎨 Processing request: {size} steps={steps} guidance={guidance_scale}")
                
                # Convert base64 to images
                person_image = self.base64_to_pil(person_b64).resize(size)
                mask_image = self.base64_to_pil(mask_b64).resize(size)
                garment_image = self.base64_to_pil(garment_b64).resize(size)
                
                # Image transforms
                transform = transforms.Compose([
                    transforms.ToTensor(),
                    transforms.Normalize([0.5], [0.5])
                ])
                
                mask_transform = transforms.Compose([
                    transforms.ToTensor()
                ])
                
                # Transform images
                image_tensor = transform(person_image)
                mask_tensor = mask_transform(mask_image)[:1]
                garment_tensor = transform(garment_image)
                
                # Create concatenated inputs
                inpaint_image = torch.cat([garment_tensor, image_tensor], dim=2)
                garment_mask = torch.zeros_like(mask_tensor)
                extended_mask = torch.cat([garment_mask, mask_tensor], dim=2)
                
                # Prepare prompt
                prompt = (
                    "The pair of images highlights a clothing and its styling on a model, "
                    "high resolution, 4K, 8K; "
                    "[IMAGE1] Detailed product shot of a clothing"
                    "[IMAGE2] The same cloth is worn by a model in a lifestyle setting."
                )
                
                # Generate
                generator = torch.Generator(device=self.device).manual_seed(seed)
                
                inference_start = time.time()
                
                with torch.cuda.amp.autocast(dtype=torch.bfloat16):
                    result = self.pipe(
                        height=size[1],
                        width=size[0] * 2,
                        image=inpaint_image,
                        mask_image=extended_mask,
                        num_inference_steps=steps,
                        generator=generator,
                        max_sequence_length=256,  # Reduced for memory
                        guidance_scale=guidance_scale,
                        prompt=prompt,
                    ).images[0]
                
                inference_time = time.time() - inference_start
                self.logger.info(f"✅ Inference completed in {inference_time:.2f}s")
                
                # Split results
                width_size = size[0]
                garment_result = result.crop((0, 0, width_size, size[1]))
                tryon_result = result.crop((width_size, 0, width_size * 2, size[1]))
                
                # Convert to base64
                garment_b64_out = self.pil_to_base64(garment_result)
                tryon_b64_out = self.pil_to_base64(tryon_result)
                
                # Create output tensors
                output_tensors = [
                    pb_utils.Tensor("tryon_result", np.array([tryon_b64_out], dtype=object)),
                    pb_utils.Tensor("garment_result", np.array([garment_b64_out], dtype=object))
                ]
                
                responses.append(pb_utils.InferenceResponse(output_tensors=output_tensors))
                
                # Cleanup after each request
                self.cleanup_memory()
                
            except Exception as e:
                self.logger.error(f"❌ Error processing request: {str(e)}")
                error_response = pb_utils.InferenceResponse(
                    error=pb_utils.TritonError(f"Error during inference: {str(e)}")
                )
                responses.append(error_response)
        
        return responses

    def finalize(self):
        """Cleanup when model is unloaded"""
        self.logger.info("🧹 Cleaning up model...")
        if hasattr(self, 'pipe'):
            del self.pipe
        if hasattr(self, 'transformer'):
            del self.transformer
        self.cleanup_memory()
        self.loaded = False

