"""
Fetch data from Socrata platform APIs.

This script downloads datasets from Socrata-powered government data sites.
"""

import os
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

DATA_SOURCES = {
    "accidental_drug_deaths": {
        "url": "https://data.ct.gov/api/views/rybz-nyjw/rows.csv",
        "filename": "Accidental_Drug_Related_Deaths_2012-2024.csv",
    },
    "location_validation": {
        "url": "https://data.transportation.gov/api/views/eek5-pv8d/rows.csv",
        "filename": "State_County_and_City_FIPS_Reference_Table.csv",
    },
}


def fetch(url: str, output_path: Path) -> bool:
    """Download file from URL.

    Args:
        url: Download URL
        output_path: Where to save the file

    Returns:
        True if successful, False otherwise
    """
    try:
        response = requests.get(url, timeout=60)
        response.raise_for_status()
        output_path.write_bytes(response.content)
        size_mb = len(response.content) / 1024 / 1024
        print(f"Successfully Downloaded {size_mb:.2f} MB")
        return True
    except requests.RequestException as e:
        print(f"Failed: {e}")
        return False


def main():
    """Fetch all configured datasets."""
    data_dir = Path(os.getenv("DATA_DIR", "./data"))
    data_dir.mkdir(parents=True, exist_ok=True)

    for name, config in DATA_SOURCES.items():
        print(f"\nFetching: {name}")
        output_path = data_dir / config["filename"]
        fetch(config["url"], output_path)


if __name__ == "__main__":
    main()
