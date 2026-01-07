import requests
from pathlib import Path
import yaml

BASE_DIR = Path(__file__).resolve().parents[1]

def main():
    with open(BASE_DIR / "config.yaml", "r") as f:
        config = yaml.safe_load(f)

    url = config["data_source"]["url"]
    output_path = BASE_DIR / config["paths"]["raw"]

    output_path.parent.mkdir(parents=True, exist_ok=True)

    response = requests.get(url)
    response.raise_for_status()

    output_path.write_bytes(response.content)

    print(f"Raw data saved to {output_path}")

if __name__ == "__main__":
    main()
