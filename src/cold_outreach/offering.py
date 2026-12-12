import yaml
from pathlib import Path
OFFERING_FILE = (
    Path(__file__).parent/"config"/"offering.yaml"
)

def load_offerings():
    if not OFFERING_FILE.exists():
        raise FileNotFoundError(
            f"offering catalogue not found: {OFFERING_FILE}"
        )

    with open(OFFERING_FILE, "r",  encoding="utf-8") as file:
        offerings = yaml.safe_load(file)

    if not offerings:
        raise ValueError("offering catalouge is empty")
    return offerings