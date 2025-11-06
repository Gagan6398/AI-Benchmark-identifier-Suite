"""
Model Loader Module
Handles loading and preparing different types of AI models
"""

import torch
import torch.nn as nn
from typing import Dict, Any, Tuple, Optional
from abc import ABC, abstractmethod


class ModelLoader(ABC):
    """Abstract base class for model loaders"""
    
    @abstractmethod
    def load_model(self, model_config: Dict[str, Any]) -> nn.Module:
        """Load a model based on configuration"""
        pass
    
    @abstractmethod
    def prepare_input(self, model_config: Dict[str, Any], device: str) -> Any:
        """Prepare sample input for the model"""
        pass


class VisionModelLoader(ModelLoader):
    """Loader for computer vision models"""
    
    def load_model(self, model_config: Dict[str, Any]) -> nn.Module:
        """Load vision model from torchvision or custom"""
        model_name = model_config['name']
        
        try:
            import torchvision.models as models
            
            # Get model from torchvision
            if hasattr(models, model_name):
                model = getattr(models, model_name)(pretrained=False)
                model.eval()
                return model
            else:
                raise ValueError(f"Model {model_name} not found in torchvision.models")
        except Exception as e:
            raise RuntimeError(f"Failed to load vision model {model_name}: {e}")
    
    def prepare_input(self, model_config: Dict[str, Any], device: str) -> torch.Tensor:
        """Prepare sample image input"""
        input_shape = model_config.get('input_shape', [1, 3, 224, 224])
        return torch.randn(*input_shape, device=device)


class NLPModelLoader(ModelLoader):
    """Loader for NLP models from HuggingFace"""
    
    def __init__(self):
        try:
            from transformers import AutoModel, AutoTokenizer
            self.AutoModel = AutoModel
            self.AutoTokenizer = AutoTokenizer
        except ImportError:
            raise ImportError("transformers library is required for NLP models")
    
    def load_model(self, model_config: Dict[str, Any]) -> nn.Module:
        """Load NLP model from HuggingFace"""
        model_name = model_config['name']
        
        try:
            model = self.AutoModel.from_pretrained(model_name)
            model.eval()
            return model
        except Exception as e:
            raise RuntimeError(f"Failed to load NLP model {model_name}: {e}")
    
    def prepare_input(self, model_config: Dict[str, Any], device: str) -> Dict[str, torch.Tensor]:
        """Prepare sample text input"""
        model_name = model_config['name']
        max_length = model_config.get('max_length', 128)
        
        try:
            tokenizer = self.AutoTokenizer.from_pretrained(model_name)
            sample_text = "This is a sample text for benchmarking the model performance."
            
            inputs = tokenizer(
                sample_text,
                return_tensors="pt",
                max_length=max_length,
                padding="max_length",
                truncation=True
            )
            
            # Move inputs to device
            return {k: v.to(device) for k, v in inputs.items()}
        except Exception as e:
            raise RuntimeError(f"Failed to prepare input for {model_name}: {e}")


class CustomModelLoader(ModelLoader):
    """Loader for custom PyTorch models"""
    
    def load_model(self, model_config: Dict[str, Any]) -> nn.Module:
        """Load custom model"""
        # Placeholder for custom model loading logic
        raise NotImplementedError("Custom model loading not implemented")
    
    def prepare_input(self, model_config: Dict[str, Any], device: str) -> Any:
        """Prepare custom input"""
        raise NotImplementedError("Custom input preparation not implemented")


class ModelFactory:
    """Factory for creating appropriate model loaders"""
    
    _loaders = {
        'vision': VisionModelLoader,
        'nlp': NLPModelLoader,
        'custom': CustomModelLoader
    }
    
    @classmethod
    def get_loader(cls, model_type: str) -> ModelLoader:
        """Get appropriate model loader based on type"""
        loader_class = cls._loaders.get(model_type.lower())
        if loader_class is None:
            raise ValueError(f"Unknown model type: {model_type}")
        return loader_class()
    
    @classmethod
    def load_model_with_config(cls, model_config: Dict[str, Any], 
                              device: str = 'cuda') -> Tuple[nn.Module, Any]:
        """Load model and prepare input based on configuration"""
        model_type = model_config.get('type', 'vision')
        loader = cls.get_loader(model_type)
        
        model = loader.load_model(model_config)
        model = model.to(device)
        
        sample_input = loader.prepare_input(model_config, device)
        
        return model, sample_input
