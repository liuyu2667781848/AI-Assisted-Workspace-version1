# -*- coding: utf-8 -*-
"""AI-Assisted Workspace — entry point."""
import sys
from pathlib import Path

# Ensure this folder is on sys.path so `import aiws` works
_HERE = Path(__file__).resolve().parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

from aiws.app import main

if __name__ == "__main__":
    main()
