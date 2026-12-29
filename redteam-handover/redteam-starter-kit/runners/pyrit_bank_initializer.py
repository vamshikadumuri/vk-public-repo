"""PyRIT initializer: load every banking attack dataset in datasets/pyrit/ into PyRIT's memory.

Listed under `initialization_scripts` in runners/pyrit_conf.example.yaml, so it runs
when the PyRIT backend starts. After that, scenarios can use the dataset by name:

    pyrit_scan run foundry.red_team_agent --target openai_chat \
        --techniques easy --datasets inhouse_banking_objectives:5
"""

import os
from pathlib import Path

from pyrit.memory import CentralMemory
from pyrit.models import SeedDataset
from pyrit.setup.initializers import PyRITInitializer

DEFAULT_DIR = Path(__file__).resolve().parent.parent / "datasets" / "pyrit"
DATASET_DIR = Path(os.environ.get("REDTEAM_DATASET_DIR") or DEFAULT_DIR)


class BankDatasetInitializer(PyRITInitializer):
    """Load the bank's own attack objectives so scenarios can use them by name."""

    async def initialize_async(self) -> None:
        datasets = [SeedDataset.from_yaml_file(p) for p in sorted(DATASET_DIR.glob("*.prompt"))]
        if not datasets:
            raise FileNotFoundError(f"No .prompt files in {DATASET_DIR}")
        await CentralMemory.get_memory_instance().add_seed_datasets_to_memory_async(
            datasets=datasets, added_by="redteam-platform")
