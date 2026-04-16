import sys
from pathlib import Path

# Get the project root folder (the folder above "tests")
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Add project root to Python path if not already there
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))