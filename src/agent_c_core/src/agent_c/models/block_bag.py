from typing import Any

from agent_c.util.observable import ObservableDict
from agent_c.models.instruction_block import BaseInstructionBlock
from agent_c.util import to_snake_case



class BlockBag(ObservableDict):
    """
    Custom container that handles block serialization/deserialization ensuring
    that block models not known to core cane be instantiated correctly.
    """

    @classmethod
    def __get_validators__(cls):
        yield cls.validate

    @classmethod
    def validate(cls, v):
        if isinstance(v, dict):
            result = {}
            for key, value in v.items():
                if isinstance(value, BaseInstructionBlock):
                    result[key] = value
                elif isinstance(value, dict) or value is None:
                    from agent_c.util.registries.block import BlockRegistry
                    result[key] = BlockRegistry.create(key, value)
                elif isinstance(value, BaseInstructionBlock):
                    result[key] = value
                elif isinstance(value, str):
                    from agent_c.util.registries.block import BlockRegistry
                    if BlockRegistry.is_block_registered(value):
                        block = BlockRegistry.create(value)
                        result[block.block_type] = block
                    else:
                        raise ValueError(f"Block type '{value}' is not registered in BlockRegistry.")
                else:
                    raise ValueError(f"Block value must be a BasePromptBlock instance or dict, got {type(value)}")
            return cls(result)
        elif isinstance(v, list):
            result = {}
            for item in v:
                if isinstance(item, BaseInstructionBlock):
                    result[item.block_type] = item
                elif isinstance(item, dict):
                    from agent_c.util.registries.block import BlockRegistry
                    block = BlockRegistry.create(item.get('block_type', 'unknown'), item)
                    result[block.block_type] = block
                elif isinstance(item, str):
                    from agent_c.util.registries.block import BlockRegistry
                    if BlockRegistry.is_block_registered(item):
                        block = BlockRegistry.create(item)
                        result[block.block_type] = block
                    else:
                        raise ValueError(f"Block type '{item}' is not registered in BlockRegistry.")
                else:
                    raise ValueError(f"Block value must be a BasePromptBlock instance or dict, got {type(item)}")
            return cls(result)
        return v

    @property
    def block_types(self) -> list[str]:
        return list(self.keys())

    @classmethod
    def __get_pydantic_core_schema__(cls, source_type, handler):
        from pydantic_core import core_schema

        def validate_block_bag(value: Any) -> 'BlockBag':
            if isinstance(value, cls):
                return value
            if isinstance(value, dict):
                return cls(value)
            if hasattr(value, 'items'):
                return cls(value)
            raise ValueError(f"Cannot convert {type(value)} to BlockBag")

        return core_schema.no_info_plain_validator_function(validate_block_bag)

    @staticmethod
    def _normalize_key(item):
        """Extract the logic for normalizing keys into a separate method."""
        if isinstance(item, type):
            return to_snake_case(item.__name__)
        elif isinstance(item, str):
            return to_snake_case(item)
        elif isinstance(item, object):
            return to_snake_case(item.__class__.__name__)
        else:
            return item

    def __getitem__(self, item) -> BaseInstructionBlock:
        item_key = self._normalize_key(item)

        try:
            return super().__getitem__(item_key)
        except KeyError:
            from agent_c.util.registries.block import BlockRegistry
            # If the item is not found, try to create it from the registry
            if item_key != "shape" and BlockRegistry.is_block_registered(item_key):
                value = BlockRegistry.create(item_key)
                self[item] = value
                return value

            raise KeyError(f"Block '{item}' not found in bag and not registered in BlockRegistry.")

    def __setitem__(self, key, value):
        key = self._normalize_key(key)

        if isinstance(value, dict):
            from agent_c.util.registries.block import BlockRegistry
            value = BlockRegistry.create(key, value)
        elif not isinstance(value, BaseInstructionBlock):
            raise ValueError(f"Item type must be derived from BaseInstructionBlock or dict. Got {type(value)}")

        super().__setitem__(key, value)

    def __getattr__(self, name: str) -> Any:
        """
        Override __getattr__ to ensure dot notation uses the same key normalization
        logic as bracket notation.
        """
        # First, check if we're trying to access a special/private attribute
        if name.startswith('__') and name.endswith('__'):
            raise AttributeError(f"{type(self).__name__!r} object has no attribute {name!r}")

        try:
            return self.__getitem__(name)
        except KeyError as e:
            raise AttributeError(str(e)) from e

    def __setattr__(self, name: str, value: Any) -> None:
        """
        Override __setattr__ to ensure dot notation uses the same logic as bracket notation.
        """
        if name.startswith('_') or hasattr(type(self), name):
            super().__setattr__(name, value)
        else:
            self.__setitem__(name, value)

    def __delattr__(self, name: str) -> None:
        """
        Handle attribute deletion to maintain consistency.
        """
        try:
            super().__delattr__(name)
        except AttributeError:
            try:
                super().__delitem__(self._normalize_key(name))
            except KeyError:
                raise AttributeError(
                    f"{type(self).__name__!r} object has no attribute {name!r} "
                    f"and no dictionary key {name!r}"
                )

    def __contains__(self, item) -> bool:
        return super().__contains__(self._normalize_key(item))

