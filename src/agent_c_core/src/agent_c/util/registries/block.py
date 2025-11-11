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
    def register_block_class(cls, block_class: Type[BaseInstructionBlock], block_type: str = None) -> Type[BaseInstructionBlock]:
        """Register a block class with its block_type string"""
        if block_type:
            type_name = block_type
        else:
            # Try to get it from the model's field default
            if hasattr(block_class, 'model_fields') and 'block_type' in block_class.model_fields:
                field = block_class.model_fields['block_type']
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
    def register_block(cls, block_type: str, block_instance: BaseInstructionBlock) -> None:
        """Register a block instance with its block_type string"""
        cls._blocks[block_type] = block_instance.model_copy()

    @classmethod
    def register_block_dict(cls, block_type: str, block_data: Dict[str, Any]) -> BaseInstructionBlock:
        """Register a block instance from a dictionary"""
        block_instance = cls.create(block_type=block_type, data=block_data)
        cls.register_block(block_type, block_instance)
        return block_instance

    @classmethod
    def register_with_block_type(cls, block_type: str):
        """Decorator for manual registration with explicit block_type"""

        def decorator(block_class: Type[BaseInstructionBlock]) -> Type[BaseInstructionBlock]:
            return cls.register_block_class(block_class, block_type)

        return decorator

    @classmethod
    def get_model_class(cls, block_type: str, allow_base: Optional[bool] = True) -> Type[BaseInstructionBlock]:
        """Get a block class by its block_type string"""
        if block_type not in cls._model_registry:
            if allow_base:
                from agent_c.models.instruction_block import  BaseInstructionBlock
                return BaseInstructionBlock

            raise ValueError(f"block type '{block_type}' is not registered")

        return cls._model_registry[block_type]

    @classmethod
    def create(cls, block_type: Optional[str] = None, data: Optional[Dict[str, Any]] = None) -> BaseInstructionBlock:
        """Create a block instance from data dictionary"""
        if block_type is None and data is not None:
            block_type = data.get('block_type')

        if block_type is None:
            raise ValueError("'block_type' is required to create a block instance")

        if data is None:
            if not cls.is_block_registered(block_type):
                raise ValueError(f"No data provided and block_type '{block_type}' is not registered")

        if block_type in cls._blocks:
            block = cls._blocks[block_type].model_copy(update=data)
            if block.changed_on_disk():
                from agent_c.prompt_rendering.instruction_block_loader import InstructionBlockLoader
                return InstructionBlockLoader.instance().load_block_from_file(Path(block.path_on_disk))

        if cls.is_block_model_registered(block_type):
            block_class = cls.get_model_class(block_type)
            return block_class(**data)

        if data:
            if data.get('is_tool_block', False):
                from agent_c.models.instruction_block import BaseToolInstructionBlock
                return BaseToolInstructionBlock(**data)

            from agent_c.models.instruction_block import BaseInstructionBlock
            return BaseInstructionBlock(**data)

        raise ValueError(f"block type '{block_type}' is not registered or does not have a model class, and no data provided to create an instance")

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
