"""
Fetch accidental drug deaths data from source with metadata tracking.

This script downloads the dataset from CT data.gov and records metadata
about the fetch operation for tracking and reproducibility.
"""

import sys
import io
import re
import requests
import json
import os
from pathlib import Path
from datetime import datetime
from typing import Dict, Any, Optional
import hashlib
from bs4 import BeautifulSoup
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Set UTF-8 encoding for Windows console compatibility
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')


class DataFetcher:
    """Fetches datasets from remote sources with metadata tracking."""

    def __init__(self, data_dir: Optional[str] = None):
        # Use DATA_DIR from environment, or default to ./data
        if data_dir is None:
            data_dir = os.getenv("DATA_DIR", "./data")
        # Don't use resolve() to avoid Windows/WSL path issues
        self.data_dir = Path(data_dir).expanduser()
        self.data_dir.mkdir(parents=True, exist_ok=True)

    def scrape_dataset_metadata(self, dataset_url: str) -> Dict[str, Any]:
        """
        Scrape metadata from data.gov dataset page.

        Args:
            dataset_url: The data.gov dataset page URL

        Returns:
            Dict containing scraped metadata
        """
        metadata = {
            "dataset_title": "",
            "dataset_description": "",
            "dataset_publisher": "",
            "dataset_issued": "",
            "dataset_modified": "",
            "contact_name": "",
            "contact_email": "",
            "access_level": "",
            "dataset_tags": [],
            "dataset_license": ""
        }

        try:
            response = requests.get(dataset_url, timeout=30)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')

            # Try to extract metadata from the page
            # Title
            title_elem = soup.find('h1') or soup.find('title')
            if title_elem:
                metadata["dataset_title"] = title_elem.get_text(strip=True)

            # Description - try multiple sources
            desc_elem = soup.find('div', class_='note') or soup.find('div', attrs={'data-module': 'note'})
            if desc_elem:
                metadata["dataset_description"] = desc_elem.get_text(strip=True)[:500]

            # Try meta tags if not found
            if not metadata["dataset_description"]:
                meta_desc = soup.find('meta', attrs={'name': 'description'}) or soup.find('meta', attrs={'property': 'og:description'})
                if meta_desc:
                    metadata["dataset_description"] = meta_desc.get('content', '')[:500]

            # Last modified - try multiple patterns
            modified_elem = soup.find('th', string=re.compile(r'Modified|Last Updated'))
            if modified_elem:
                td = modified_elem.find_parent('tr').find('td') if modified_elem.find_parent('tr') else None
                if td:
                    metadata["dataset_modified"] = td.get_text(strip=True)

            # Try finding by th scope="row" with text "modified"
            if not metadata["dataset_modified"]:
                modified_th = soup.find('th', scope='row', string='modified')
                if modified_th:
                    td = modified_th.find_parent('tr').find('td')
                    if td:
                        metadata["dataset_modified"] = td.get_text(strip=True)

            # Try finding sidebar section label
            if not metadata["dataset_modified"]:
                modified_label = soup.find('div', class_='sidebar-section__label', string=re.compile(r'Dataset Last Modified'))
                if modified_label:
                    next_div = modified_label.find_next_sibling('div')
                    if next_div:
                        metadata["dataset_modified"] = next_div.get_text(strip=True)

            # Publisher
            publisher_elem = soup.find('th', string=re.compile(r'publisher|Publisher|Organization', re.I))
            if publisher_elem:
                td = publisher_elem.find_parent('tr').find('td') if publisher_elem.find_parent('tr') else None
                if td:
                    td_text = td.get_text(strip=True)
                    # Try to extract JSON from the text
                    json_match = re.search(r'\{[^\}]*"name"[^\}]*\}', td_text)
                    if json_match:
                        try:
                            publisher_data = json.loads(json_match.group())
                            metadata["dataset_publisher"] = publisher_data.get("name", "")
                        except json.JSONDecodeError:
                            # Use as-is if JSON parsing fails
                            metadata["dataset_publisher"] = td_text
                    else:
                        metadata["dataset_publisher"] = td_text

            # Issued date - try multiple patterns
            issued_elem = soup.find('th', string=re.compile(r'Issued'))
            if issued_elem:
                td = issued_elem.find_parent('tr').find('td') if issued_elem.find_parent('tr') else None
                if td:
                    metadata["dataset_issued"] = td.get_text(strip=True)

            # Try finding by th scope="row" with text "issued"
            if not metadata["dataset_issued"]:
                issued_th = soup.find('th', scope='row', string='issued')
                if issued_th:
                    td = issued_th.find_parent('tr').find('td')
                    if td:
                        metadata["dataset_issued"] = td.get_text(strip=True)

            # Try finding sidebar section label
            if not metadata["dataset_issued"]:
                issued_label = soup.find('div', class_='sidebar-section__label', string=re.compile(r'Dataset Issued'))
                if issued_label:
                    next_div = issued_label.find_next_sibling('div')
                    if next_div:
                        metadata["dataset_issued"] = next_div.get_text(strip=True)

            # Access level
            access_elem = soup.find('th', string=re.compile(r'accessLevel|Access Level'))
            if access_elem:
                td = access_elem.find_parent('tr').find('td') if access_elem.find_parent('tr') else None
                if td:
                    metadata["access_level"] = td.get_text(strip=True)

            # Try finding by th scope="row" with text "accessLevel"
            if not metadata["access_level"]:
                access_th = soup.find('th', scope='row', string='accessLevel')
                if access_th:
                    td = access_th.find_parent('tr').find('td')
                    if td:
                        metadata["access_level"] = td.get_text(strip=True)

            # Contact point - may be JSON or plain text
            contact_elem = soup.find('th', string=re.compile(r'contactPoint|Contact'))
            if contact_elem:
                td = contact_elem.find_parent('tr').find('td') if contact_elem.find_parent('tr') else None
                if td:
                    td_text = td.get_text(strip=True)
                    # Try to parse as JSON first
                    try:
                        contact_data = json.loads(td_text)
                        metadata["contact_name"] = contact_data.get("fn", "")
                        email = contact_data.get("hasEmail", "")
                        if email.startswith("mailto:"):
                            email = email[7:]
                        metadata["contact_email"] = email
                    except json.JSONDecodeError:
                        # Not JSON, try to extract email with regex
                        email_match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', td_text)
                        if email_match:
                            metadata["contact_email"] = email_match.group()
                        # Use remaining text as name
                        name_text = re.sub(r'[\w\.-]+@[\w\.-]+\.\w+', '', td_text).strip()
                        metadata["contact_name"] = name_text

            # Tags/Keywords - try multiple sources
            tags_elem = soup.find_all('a', href=re.compile(r'/tag/'))
            if tags_elem:
                metadata["dataset_tags"] = [tag.get_text(strip=True) for tag in tags_elem[:10]]

            # If no tags found, look for keywords in HTML content
            if not metadata["dataset_tags"]:
                # Common keywords for this dataset
                keyword_patterns = [r'\b(death|drug|heroin|ocme|opioid|overdose|substance abuse|health|connecticut)\b']
                for pattern in keyword_patterns:
                    matches = re.findall(pattern, response.text, re.IGNORECASE)
                    if matches:
                        # Add unique matches
                        for match in set(matches):
                            if match.lower() not in [t.lower() for t in metadata["dataset_tags"]]:
                                metadata["dataset_tags"].append(match)
                            if len(metadata["dataset_tags"]) >= 10:
                                break
                    if len(metadata["dataset_tags"]) >= 10:
                        break

            # License - look for SPDX or license information
            license_elem = soup.find('th', string=re.compile(r'License'))
            if license_elem:
                td = license_elem.find_parent('tr').find('td') if license_elem.find_parent('tr') else None
                if td:
                    metadata["dataset_license"] = td.get_text(strip=True)

        except Exception as e:
            print(f"[WARNING] Could not scrape metadata: {e}")

        return metadata

    def fetch_with_metadata(
        self,
        csv_url: str,
        filename: str,
        dataset_url: Optional[str] = None,
        metadata_file: str = "fetch_metadata.json"
    ) -> Dict[str, Any]:
        """
        Fetch data from CSV URL and record metadata.

        Args:
            csv_url: Direct CSV download URL
            filename: Local filename to save the data
            dataset_url: Optional dataset page URL for scraping metadata
            metadata_file: Name of metadata file to store fetch info

        Returns:
            Dict containing fetch metadata
        """
        output_path = self.data_dir / filename
        metadata_path = self.data_dir / metadata_file

        fetch_timestamp = datetime.utcnow().isoformat()

        print(f"Fetching data from: {csv_url}")
        print(f"Saving to: {output_path}")

        # Scrape dataset metadata if URL provided
        scraped_metadata = {}
        if dataset_url:
            print(f"Scraping metadata from: {dataset_url}")
            scraped_metadata = self.scrape_dataset_metadata(dataset_url)

        try:
            response = requests.get(csv_url, stream=True, timeout=60)
            response.raise_for_status()

            # Calculate checksum during download
            sha256_hash = hashlib.sha256()
            content = b""

            for chunk in response.iter_content(chunk_size=8192):
                content += chunk
                sha256_hash.update(chunk)

            checksum = sha256_hash.hexdigest()

            # Save the data
            output_path.write_bytes(content)

            # Create metadata record
            metadata = {
                "csv_url": csv_url,
                "dataset_url": dataset_url,
                "filename": filename,
                "fetch_timestamp": fetch_timestamp,
                "content_length": len(content),
                "sha256_checksum": checksum,
                "status": "success",
                "http_status": response.status_code,
                "content_type": response.headers.get("Content-Type", "unknown"),
                **scraped_metadata
            }

            # Update metadata history
            self._update_metadata_history(metadata_path, metadata)

            print(f"✅ Successfully fetched {len(content):,} bytes ({len(content) / 1024 / 1024:.2f} MB)")
            print(f"   SHA256: {checksum}")
            print(f"   Timestamp: {fetch_timestamp}")

            if scraped_metadata.get("dataset_title"):
                print(f"   Dataset: {scraped_metadata['dataset_title']}")
            if scraped_metadata.get("dataset_modified"):
                print(f"   Last Modified: {scraped_metadata['dataset_modified']}")

            return metadata

        except requests.RequestException as e:
            error_metadata = {
                "csv_url": csv_url,
                "dataset_url": dataset_url,
                "filename": filename,
                "fetch_timestamp": fetch_timestamp,
                "status": "error",
                "error": str(e),
                **scraped_metadata
            }
            self._update_metadata_history(metadata_path, error_metadata)
            raise

    def _update_metadata_history(self, metadata_path: Path, new_entry: Dict[str, Any]):
        """Append new metadata entry to history file."""
        history = []

        if metadata_path.exists():
            try:
                history = json.loads(metadata_path.read_text())
            except json.JSONDecodeError:
                history = []

        history.append(new_entry)

        # Keep only last 10 entries
        history = history[-10:]

        metadata_path.write_text(json.dumps(history, indent=2))


# Data source configuration
DATA_SOURCES = {
    "accidental_drug_deaths": {
        "csv_url": "https://data.ct.gov/api/views/rybz-nyjw/rows.csv?accessType=DOWNLOAD",
        "dataset_url": "https://catalog.data.gov/dataset/accidental-drug-related-deaths-2012-2024",
        "filename": "Accidental_Drug_Related_Deaths_2012-2024.csv"
    },
    "location_validation": {
        "csv_url": "https://data.transportation.gov/api/views/eek5-pv8d/rows.csv?accessType=DOWNLOAD",
        "dataset_url": "https://data.transportation.gov/Railroads/State-County-and-City-FIPS-Reference-Table/eek5-pv8d/about_data",
        "filename": "State,_County_and_City_FIPS_Reference_Table_20260419.csv"
    }
}


def main():
    """Main fetch function."""
    fetcher = DataFetcher()

    for name, config in DATA_SOURCES.items():
        print(f"\n{'='*60}")
        print(f"Fetching: {name}")
        print(f"{'='*60}")

        try:
            metadata = fetcher.fetch_with_metadata(
                csv_url=config["csv_url"],
                dataset_url=config["dataset_url"],
                filename=config["filename"]
            )
            print(f"\nMetadata saved to: {fetcher.data_dir / 'fetch_metadata.json'}")

        except Exception as e:
            print(f"\n❌ Failed to fetch {name}: {e}")
            continue


if __name__ == "__main__":
    main()
