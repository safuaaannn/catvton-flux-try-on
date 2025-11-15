import triton_python_backend_utils as pb_utils
import torch
import base64
import json
import io
import numpy as np
from diffusers.utils import load_image
from diffusers import FluxFillPipeline, FluxTransformer2DModel
from torchvision import transforms
from PIL import Image
import logging

class TritonPythonModel:
    def initialize(self, args):
        self.logger = logging.getLogger(__name__)
        self.model_config = json.loads(args['model_config'])
        
        # Get HuggingFace token from environment or config
        import os
        self.hf_token = os.getenv("HUGGINGFACE_TOKEN", "")
        if not self.hf_token:
            self.logger.warning("HUGGINGFACE_TOKEN not set. Some models may require authentication.")
        
        # Initialize model
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.logger.info(f"Using device: {self.device}")
        
        try:
            # Load base transformer
            self.logger.info("Loading base transformer...")
            self.transformer = FluxTransformer2DModel.from_pretrained(
                "xiaozaa/flux1-fill-dev-diffusers",
                torch_dtype=torch.bfloat16,
                token=self.hf_token
            )
            
            # Load LoRA weights
            self.logger.info("Loading LoRA weights...")
            state_dict, network_alphas = FluxFillPipeline.lora_state_dict(
                pretrained_model_name_or_path_or_dict="xiaozaa/catvton-flux-lora-alpha",
                weight_name="pytorch_lora_weights.safetensors",
                return_alphas=True,
                token=self.hf_token
            )
            
            # Validate LoRA format
            is_correct_format = all("lora" in key or "dora_scale" in key for key in state_dict.keys())
            if not is_correct_format:
                raise ValueError("Invalid LoRA checkpoint.")
            
            # Load LoRA into transformer
            FluxFillPipeline.load_lora_into_transformer(
                state_dict=state_dict,
                network_alphas=network_alphas,
                transformer=self.transformer,
            )
            
            # Create pipeline
            self.logger.info("Creating pipeline...")
            self.pipe = FluxFillPipeline.from_pretrained(
                "black-forest-labs/FLUX.1-dev",
                transformer=self.transformer,
                torch_dtype=torch.bfloat16,
                token=self.hf_token
            ).to(self.device)
            
            self.pipe.transformer.to(torch.bfloat16)
            self.logger.info("Model loaded successfully!")
            
        except Exception as e:
            self.logger.error(f"Error loading model: {str(e)}")
            raise e
        
        # Image transforms
        self.transform = transforms.Compose([
            transforms.ToTensor(),
            transforms.Normalize([0.5], [0.5])
        ])
        
        self.mask_transform = transforms.Compose([
            transforms.ToTensor()
        ])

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
                # Get inputs
                person_b64 = pb_utils.get_input_tensor_by_name(request, "person_image").as_numpy()[0].decode('utf-8')
                mask_b64 = pb_utils.get_input_tensor_by_name(request, "mask_image").as_numpy()[0].decode('utf-8')
                garment_b64 = pb_utils.get_input_tensor_by_name(request, "garment_image").as_numpy()[0].decode('utf-8')
                
                # Get optional parameters
                seed_tensor = pb_utils.get_input_tensor_by_name(request, "seed")
                steps_tensor = pb_utils.get_input_tensor_by_name(request, "steps")
                guidance_tensor = pb_utils.get_input_tensor_by_name(request, "guidance_scale")
                
                seed = int(seed_tensor.as_numpy()[0]) if seed_tensor is not None else 42
                steps = int(steps_tensor.as_numpy()[0]) if steps_tensor is not None else 50
                guidance_scale = float(guidance_tensor.as_numpy()[0]) if guidance_tensor is not None else 30.0
                size = (576, 768)
                
                # Convert base64 to images
                person_image = self.base64_to_pil(person_b64).resize(size)
                mask_image = self.base64_to_pil(mask_b64).resize(size)
                garment_image = self.base64_to_pil(garment_b64).resize(size)
                
                # Transform images
                image_tensor = self.transform(person_image)
                mask_tensor = self.mask_transform(mask_image)[:1]
                garment_tensor = self.transform(garment_image)
                
                # Create concatenated images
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
                
                result = self.pipe(
                    height=size[1],
                    width=size[0] * 2,
                    image=inpaint_image,
                    mask_image=extended_mask,
                    num_inference_steps=steps,
                    generator=generator,
                    max_sequence_length=512,
                    guidance_scale=guidance_scale,
                    prompt=prompt,
                ).images[0]
                
                # Split results
                width = size[0]
                garment_result = result.crop((0, 0, width, size[1]))
                tryon_result = result.crop((width, 0, width * 2, size[1]))
                
                # Convert to base64
                garment_b64_out = self.pil_to_base64(garment_result)
                tryon_b64_out = self.pil_to_base64(tryon_result)
                
                # Create response
                output_tensors = [
                    pb_utils.Tensor("tryon_result", np.array([tryon_b64_out], dtype=object)),
                    pb_utils.Tensor("garment_result", np.array([garment_b64_out], dtype=object))
                ]
                
                responses.append(pb_utils.InferenceResponse(output_tensors=output_tensors))
                
            except Exception as e:
                self.logger.error(f"Error processing request: {str(e)}")
                error_response = pb_utils.InferenceResponse(
                    error=pb_utils.TritonError(f"Error during inference: {str(e)}")
                )
                responses.append(error_response)
        
        return responses

