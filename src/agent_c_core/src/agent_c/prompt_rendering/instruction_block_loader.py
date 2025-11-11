from pathlib import Path
from typing import TypeVar, Optional, List, Type

import yaml

from agent_c.util.logging_utils import LoggingManager
from agent_c.util import SingletonCacheMeta
from agent_c.config.config_loader import ConfigLoader
from agent_c.models.instruction_block import BaseInstructionBlock
from agent_c.util.registries.block import BlockRegistry

T = TypeVar('T', bound=BaseInstructionBlock)

_singleton_instance = None

class InstructionBlockLoader(ConfigLoader, metaclass=SingletonCacheMeta):

    def __init__(self, config_path: Optional[str] = None):
        super().__init__(config_path)
        global _singleton_instance
        if _singleton_instance is None:
            _singleton_instance = self

        logging_manager = LoggingManager(__name__)
        self.logger = logging_manager.get_logger()
        self.blocks_folder = Path(self.config_path).joinpath("blocks")
        self.registry: Type[BlockRegistry] = BlockRegistry

    @classmethod
    def mock(cls, mock_instance):
        """
        Mock the AgentConfigLoader instance for testing purposes.

        Args:
            mock_instance: The mock instance to use for testing
        """
        global _singleton_instance
        _singleton_instance = mock_instance

    @classmethod
    def instance(cls) -> 'InstructionBlockLoader':
        """
        Get the singleton instance of InstructionBlockLoader.

        If it doesn't exist, create a new one with default parameters.
        """
        global _singleton_instance
        if _singleton_instance is None:
            _singleton_instance = cls()
        return _singleton_instance

    def _discover_blocks(self) -> List[str]:
        """
        Globs the blocks folder for all YAML files.
        Returns a list of their paths, relative to the blocks folder.
        """
        if not self.blocks_folder.exists():
            self.logger.warning(f"blocks folder {self.blocks_folder} does not exist.")
            raise RuntimeError(f"blocks folder {self.blocks_folder} does not exist.")

        # TODO: Check for markdown files as well, build and empty block model with just the prompt
        block_files = []
        for ext in ['.yaml', '.yml', '.md']:
            block_files.extend(list(self.blocks_folder.glob(f"**/*.{ext}")))
        if not block_files:
            self.logger.warning("No block files found in the blocks folder.")
            return []

        relative_paths = [str(file.relative_to(self.blocks_folder)) for file in block_files]
        self.logger.info(f"Discovered {len(relative_paths)} block files")
        return relative_paths

    def load_blocks(self):
        """
        Load all blocks from the blocks folder.
        Returns a list of block instances.
        """
        block_files = self._discover_blocks()
        if not block_files:
            self.logger.warning("No blocks to load.")
            return []

        for file_path in block_files:
            full_path = self.blocks_folder.joinpath(file_path)
            try:
                self.load_block_from_file(full_path)
            except Exception as e:
                self.logger.error(f"Failed to load block from {file_path}: {e}")

    def load_block_from_file(self, file_path: Path) -> Optional[BaseInstructionBlock]:
        """
        Load a block from a YAML file.
        Args:
            file_path: The path to the YAML file.
        Returns:
            An instance of the block.
        """
        if not file_path.exists():
            self.logger.error(f"block file {file_path} does not exist.")
            raise FileNotFoundError(f"block file {file_path} does not exist.")

        try:

            if file_path.suffix in ['.yml', '.yaml']:
                key = ("/".join(file_path.parts)).removesuffix(".yaml").removesuffix(".yml")
                with file_path.open('r', encoding='utf-8') as f:
                    block_data = yaml.load(f, Loader=yaml.FullLoader)
            else:
                key = ("/".join(file_path.parts)).removesuffix(".md")
                with file_path.open('r', encoding='utf-8') as f:
                    template = f.read()

                block_data = {
                    'block_type': key,
                    'block_description': f"This is a block loaded from {file_path}",
                    'template': template,
                    'is_include': True,
                }

            block_data['path_on_disk'] = str(file_path)
            block_instance = self.registry.register_block_dict(key, block_data)

            self.logger.info(f"Loaded block {key} from {file_path}")

            return block_instance
        except Exception as e:
            self.logger.error(f"Error loading block from {file_path}: {e}")
            return None

    def save_block_from_registry(self, block_type: str, file_path: Optional[Path] = None) -> bool:
        """
        Save a block from the registry to a YAML file.
        Args:
            block_type: The type of the block to save.
            file_path: Optional path to save the block. If None, uses the default path.
        Returns:
            True if saved successfully, False otherwise.
        """
        if not self.registry.is_block_registered(block_type):
            self.logger.error(f"block type {block_type} is not registered.")
            return False

        block_instance = self.registry.create(block_type)
        if not block_instance:
            self.logger.error(f"No block instance found for type {block_type}.")
            return False

        file_path = block_instance.path_on_disk if file_path is None else file_path

        if file_path is None:
            file_path = self.blocks_folder.joinpath(f"{block_type}.yaml")

        try:
            with file_path.open('w', encoding='utf-8') as f:
                yaml.dump(block_instance.model_dump(), f, allow_unicode=True, sort_keys=False)
            self.logger.info(f"Saved block {block_type} to {file_path}")
            return True
        except Exception as e:
            self.logger.error(f"Error saving block {block_type} to {file_path}: {e}")
            return False