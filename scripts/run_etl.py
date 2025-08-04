#!/usr/bin/env python3
"""Script to run the ETL pipeline."""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from etl.main import main

if __name__ == "__main__":
    try:
        result = main()
        print(f"ETL pipeline completed successfully: {result}")
    except Exception as e:
        print(f"ETL pipeline failed: {e}")
        sys.exit(1) 