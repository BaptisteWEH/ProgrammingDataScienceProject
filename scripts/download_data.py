# Automated dataset downloader for the OpenSky Network COVID-19 project
# Downloads the April-May 2020 OpenSky flightlists (Zenodo) and OurAirports airports.csv into data/

from pathlib import Path
import requests


# Dataset sources to download into the local data/ directory
DATA_SOURCES = {
    "flightlist_20200401_20200430.csv.gz": (
        "https://zenodo.org/records/7923702/files/"
        "flightlist_20200401_20200430.csv.gz?download=1"
    ),
    "flightlist_20200501_20200531.csv.gz": (
        "https://zenodo.org/records/7923702/files/"
        "flightlist_20200501_20200531.csv.gz?download=1"
    ),
    "airports.csv": (
        "https://davidmegginson.github.io/ourairports-data/airports.csv"
    ),
}


# Function for streaming and saving a single remote file without overwriting existing files
# Input: url (str), destination (Path), chunk_size (int, default 1048576 bytes)
# Output: bool (True if downloaded, False if skipped because file already exists)
def download_file(url, destination, chunk_size=1024 * 1024):
    # Skip download if the target file is already present locally
    if destination.exists() and destination.stat().st_size > 0:
        print(f"[SKIP] {destination.name} already exists ({destination.stat().st_size / 1e6:.1f} MB).")
        return False

    # Write to a temporary .part file first to avoid leaving corrupted files on interruption
    temp_path = destination.with_suffix(destination.suffix + ".part")
    print(f"[DOWNLOAD] Fetching {destination.name} from {url} ...")

    # Stream the HTTP response in chunks to keep memory usage low
    with requests.get(url, stream=True, timeout=60) as response:
        response.raise_for_status()
        downloaded_bytes = 0
        with open(temp_path, "wb") as file_handle:
            for chunk in response.iter_content(chunk_size=chunk_size):
                if chunk:
                    file_handle.write(chunk)
                    downloaded_bytes += len(chunk)

    # Atomically move the completed temporary file to its final destination
    temp_path.replace(destination)
    print(f"[DONE] Saved {destination.name} ({downloaded_bytes / 1e6:.1f} MB).")
    return True


# Function for downloading all required project datasets into the repository data/ folder
# Input: data_dir (Path or None; defaults to <repo_root>/data)
# Output: dict mapping each filename (str) to its local Path
def download_all_datasets(data_dir=None):
    # Resolve the default data/ folder relative to the repository root
    if data_dir is None:
        data_dir = Path(__file__).resolve().parent.parent / "data"
    else:
        data_dir = Path(data_dir)

    # Ensure the destination directory exists
    data_dir.mkdir(parents=True, exist_ok=True)

    # Download each dataset file if missing
    downloaded_paths = {}
    for filename, url in DATA_SOURCES.items():
        target_path = data_dir / filename
        download_file(url, target_path)
        downloaded_paths[filename] = target_path

    return downloaded_paths


# Main execution block to run the dataset download script from the command line
if __name__ == "__main__":
    paths = download_all_datasets()
    print("\nAll required datasets are ready in:", next(iter(paths.values())).parent)
