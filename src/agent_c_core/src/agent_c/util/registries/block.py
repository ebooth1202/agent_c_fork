from pathlib import Path
from typing import Any, Dict, Type, TypeVar, Optional
from pydantic import ValidationError

from agent_c.models.instruction_block import BaseInstructionBlock
from agent_c.util.string import to_snake_case


BlockType = TypeVar('BlockType', bound=BaseInstructionBlock)


class BlockRegistry:
    """Registry for models with block_type field to enable polymorphic deserialization"""
    _model_registry: Dict[str, Type[BaseInstructionBlock]] = {}
    _blocks: Dict[str, BaseInstructionBlock] = {}

    @classmethod
    def register_block_class(cls, block_class: Type[BaseInstructionBlock], key: str = None) -> Type[BaseInstructionBlock]:
        """Register a block class with its block_type string"""
        if key:
            type_name = key
        else:
            # Try to get it from the model's field default
            if hasattr(block_class, 'model_fields') and 'key' in block_class.model_fields:
                field = block_class.model_fields['key']
                if hasattr(field, 'default') and field.default is not None:
                    type_name = field.default
                else:
                    # Fall back to computed name
                    type_name = to_snake_case(block_class.__name__.removesuffix('Block'))
            else:
                raise ValidationError(
                    f"block class {block_class.__name__} must have 'block_type' field or be registered with explicit block_type"
                )

        cls._model_registry[type_name] = block_class
        return block_class

    @classmethod
    def register_block(cls, key: str, block_instance: BaseInstructionBlock) -> None:
        """Register a block instance with its block_type string"""
        cls._blocks[key] = block_instance

    @classmethod
    def register_block_dict(cls, block_data: Dict[str, Any], key: Optional[str]=None) -> BaseInstructionBlock:
        """Register a block instance from a dictionary"""
        data = block_data
        if key is not None:
            if key != block_data.get('key'):
                data = block_data.copy()
                data['key'] = key


        block_instance = cls.create(key=key, data=data)
        cls.register_block(key, block_instance)
        return block_instance

    @classmethod
    def create(cls, key: Optional[str] = None, data: Optional[Dict[str, Any]] = None) -> BaseInstructionBlock:
        """Create a block instance from data dictionary"""
        if key is None and data is not None:
            key = data.get('key')

        if key is None:
            raise ValueError("'key' is required to create a block instance")

        if data is None:
            if not cls.is_block_registered(key):
                raise ValueError(f"No data provided and key '{key}' is not registered")

        if data:
            from agent_c.models.instruction_block import BaseInstructionBlock
            block =  BaseInstructionBlock(**data)
            key = key or block.get('key')
            cls._blocks[key] = block
            return block


        if key in cls._blocks:
            block = cls._blocks[key]
            if block.changed_on_disk():
                from agent_c.prompt_rendering.instruction_block_loader import InstructionBlockLoader
                return InstructionBlockLoader.update_block_from_disk(block)

            return block

        raise ValueError(f"block type '{key}' is not registered or does not have a model class, and no data provided to create an instance")

    @classmethod
    def is_block_model_registered(cls, block_type: str) -> bool:
        """Check if a block_type is registered"""
        return block_type in cls._model_registry


    @classmethod
    def is_block_registered(cls, block_type: str) -> bool:
        """Check if a block_type is registered"""
        return block_type in cls._model_registry or block_type in cls._blocks

    @classmethod
    def list_types(cls) -> list[str]:
        """List all registered block types"""
        keys = list(set(list(cls._model_registry.keys()) + list(cls._blocks.keys())))
        keys.sort()
        return keys
