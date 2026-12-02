
import requests
import os
import json

from pathlib import Path
from dotenv import load_dotenv


project_root = Path(__file__).resolve().parents[1]

env_path = project_root / ".env"

load_dotenv(dotenv_path=env_path)

token = os.getenv("EV_API_TOKEN")

if not token:
    raise ValueError("API token not found")


url = "https://ev-project-navy-mu.vercel.app/api/db/vehicles/"

headers = {
    "Authorization": f"Token {token}",
    "Accept": "application/json"
}

page_size = 10
page = 1

all_records = []


try:

    while True:

        print(f"Extracting page: {page}")

        params = {
            "page": page,
            "page_size": page_size
        }

        response = requests.get(
            url,
            headers=headers,
            params=params,
            timeout=30
        )

        response.raise_for_status()

        response_data = response.json()

        records = response_data.get("data", [])

        if not isinstance(records, list):
            raise ValueError("API data field is not a list")

        if not records:
            print("No more records available.")
            break

        all_records.extend(records)

        print("Records in current page:", len(records))
        print("Total records collected:", len(all_records))

        pagination = response_data.get("pagination", {})

        total_pages = pagination.get("total_pages")

        if total_pages is None:
            raise ValueError(
                "Pagination does not contain 'total_pages'. "
                "Inspect the actual pagination response."
            )

        if page >= total_pages:
            print("All pages extracted successfully.")
            break

        page += 1


    raw_folder = project_root / "data" / "raw" / "vehicles"

    raw_folder.mkdir(parents=True, exist_ok=True)

    file_path = raw_folder / "vehicles.json"

    output_data = {
        "data": all_records,
        "total_records": len(all_records)
    }

    with open(file_path, "w", encoding="utf-8") as file:

        json.dump(
            output_data,
            file,
            indent=4,
            ensure_ascii=False
        )

    print("\n========== EXTRACTION SUMMARY ==========")
    print("Total pages extracted:", page)
    print("Total vehicle records:", len(all_records))
    print("File saved:", file_path)
    print("========================================")


except requests.exceptions.RequestException as e:

    print("API Request Failed:", e)

except (ValueError, OSError) as e:

    print("Data Processing or File Error:", e)
