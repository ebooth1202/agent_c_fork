from pathlib import Path
from typing import TypeVar, Optional, List, Type

import yaml
import glob
from agent_c.prompt_rendering.jinjalike_template import JinjaLikeTemplate
from agent_c.util.logging_utils import LoggingManager
from agent_c.util import SingletonCacheMeta
from agent_c.config.config_loader import ConfigLoader
from agent_c.models.instruction_block import BaseInstructionBlock
from agent_c.util.markdown_utils import extract_single_code_block
from agent_c.util.registries.block import BlockRegistry

T = TypeVar('T', bound=BaseInstructionBlock)


class InstructionBlockLoader(ConfigLoader, metaclass=SingletonCacheMeta):

    def __init__(self, config_path: Optional[str] = None, key_prefix: Optional[str] = None):
        super().__init__(config_path)
        logging_manager = LoggingManager(__name__)
        self.logger = logging_manager.get_logger()
        self.blocks_folder = Path(self.config_path).joinpath("blocks")
        self.registry: Type[BlockRegistry] = BlockRegistry
        if key_prefix:
            self.key_prefix = f"{key_prefix}/blocks/"
        else:
            self.key_prefix = "blocks/"

    def _discover_blocks(self) -> List[str]:
        """
        Globs the blocks folder for all YAML files.
        Returns a list of their paths, relative to the blocks folder.
        """
        if not self.blocks_folder.exists():
            self.logger.warning(f"blocks folder {self.blocks_folder} does not exist.")
            raise RuntimeError(f"blocks folder {self.blocks_folder} does not exist.")

        block_files: List[str] = []
        for ext in ['.yaml', '.yml', '.md']:
            files = glob.glob(str(self.blocks_folder.joinpath(f"**/*{ext}")), recursive=True)
            block_files.extend(list(files))

        if not block_files:
            self.logger.warning("No block files found in the blocks folder.")
            return []
        prefix = str(self.blocks_folder)


        self.logger.info(f"Discovered {len(block_files)} block files")
        return block_files

    def to_block_key(self, block_path: str, file_path: str) -> str:
        key = file_path.removeprefix(block_path).removesuffix(".yaml").removesuffix(".yml").removesuffix(".md").replace("\\", "/").lstrip("/")

        return f"{self.key_prefix}{key}".lower()

    def load_blocks(self):
        """
        Load all blocks from the blocks folder.
        Returns a list of block instances.
        """
        block_files = self._discover_blocks()
        if not block_files:
            self.logger.warning("No blocks to load.")
            return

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
            blocks_path = str(self.blocks_folder)
            key = self.to_block_key(blocks_path, str(file_path))
            if file_path.suffix in ['.yml', '.yaml']:
                with file_path.open('r', encoding='utf-8') as f:
                    block_data = yaml.load(f, Loader=yaml.FullLoader)

                if 'key' not in block_data:
                    block_data['key'] = key

                block_data['path_on_disk'] = str(file_path)
            else:
                with file_path.open('r', encoding='utf-8') as f:
                    template = f.read()

                template, description = extract_single_code_block(template, 'description')

                if description is None or description.strip() == "":
                    description = f"Block loaded from {file_path.name}"

                block_data = {
                    'key': key,
                    'block_description': description,
                    'template': template,
                }

            block_data['path_on_disk'] = str(file_path)
            block_instance = self.registry.register_block_dict(block_data, key)

            self.logger.debug(f"Loaded block {key} from {file_path}")

            return block_instance
        except Exception as e:
            self.logger.error(f"Error loading block from {file_path}: {e}")
            return None

    @classmethod
    def update_block_from_disk(cls, block: BaseInstructionBlock):
        file_path = Path(block.path_on_disk) if block.path_on_disk else None
        if file_path is None:
            return

        if not file_path.exists():
            raise FileNotFoundError(f"block file {file_path} does not exist.")

        try:

            if file_path.suffix in ['.yml', '.yaml']:

                with file_path.open('r', encoding='utf-8') as f:
                    block_data = yaml.load(f, Loader=yaml.FullLoader)

                block.description = block_data['description']
                block.template = JinjaLikeTemplate(block_data['template'])
            else:
                with file_path.open('r', encoding='utf-8') as f:
                    template = f.read()

                template, description = extract_single_code_block(template, 'description')

                if description is None or description.strip() == "":
                    description = f"Block loaded from {file_path.name}"

                block.description = description
                block.template = JinjaLikeTemplate(template)

                return
        except Exception as e:
            LoggingManager(cls.__name__).get_logger().error(f"Error updating block from {file_path}: {e}")
            return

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