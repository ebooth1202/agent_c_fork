from pathlib import Path
from typing import TypeVar, Optional, List, Type
import glob
from agent_c.util.logging_utils import LoggingManager
from agent_c.util import SingletonCacheMeta
from agent_c.config.config_loader import ConfigLoader
from .models.base import StateMachineTemplate
from .registry import StateMachineRegistry
from ..serializers.yaml import YAMLStringSerializer

T = TypeVar('T', bound=StateMachineTemplate)


class StateMachineLoader(ConfigLoader, metaclass=SingletonCacheMeta):

    def __init__(self, config_path: Optional[str] = None, key_prefix: Optional[str] = None):
        super().__init__(config_path)
        logging_manager = LoggingManager(__name__)
        self.logger = logging_manager.get_logger()
        self.machines_folder = Path(self.config_path).joinpath("state_machines")
        self.registry: Type[StateMachineRegistry] = StateMachineRegistry
        self.key_prefix = key_prefix if key_prefix else ""

    def _discover_machines(self) -> List[str]:
        """
        Globs the machines folder for all YAML files.
        Returns a list of their paths, relative to the machines folder.
        """
        if not self.machines_folder.exists():
            self.logger.warning(f"State machine folder {self.machines_folder} does not exist.")
            raise RuntimeError(f"State machine folder {self.machines_folder} does not exist.")

        machine_files: List[str] = []
        for ext in ['.yaml', '.yml']:
            files = glob.glob(str(self.machines_folder.joinpath(f"**/*{ext}")), recursive=True)
            machine_files.extend(list(files))

        if not machine_files:
            self.logger.warning("No machine files found in the machines folder.")
            return []

        self.logger.info(f"Discovered {len(machine_files)} machine files")
        return machine_files

    def load_machines(self):
        """
        Load all state machines from the machines folder. and register them.
        """
        machine_files = self._discover_machines()
        if not machine_files:
            self.logger.warning("No machines to load.")
            return

        for file_path in machine_files:
            full_path = self.machines_folder.joinpath(file_path)
            try:
                self.load_machine_from_file(full_path)
            except Exception as e:
                self.logger.error(f"Failed to machine machine from {file_path}: {e}")

    def load_machine_from_file(self, file_path: Path) -> Optional[StateMachineTemplate]:
        """
        Load a machine template from a YAML file.
        Args:
            file_path: The path to the YAML file.
        Returns:
            An instance of the template.
        """
        if not file_path.exists():
            self.logger.error(f"machine file {file_path} does not exist.")
            raise FileNotFoundError(f"machine file {file_path} does not exist.")

        try:
            with file_path.open('r', encoding='utf-8') as f:
                template_data = YAMLStringSerializer.deserialize(f.read())

            template = StateMachineTemplate(**template_data)
            StateMachineRegistry.register_machine_template(template)

            return template
        except Exception as e:
            self.logger.error(f"Error loading machine from {file_path}: {e}")
            return None
