
import requests
import pandas as pd
from pathlib import Path

RAW_DIR = Path("data/raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)

schemes = {
    "HDFC_Top100": 125497,
    "SBI_Bluechip": 119551,
    "ICICI_Bluechip": 120503,
    "Nippon_LargeCap": 118632,
    "Axis_Bluechip": 119092,
    "Kotak_Bluechip": 120841
}

all_nav = []

for fund_name, scheme_code in schemes.items():

    print(f"\nFetching {fund_name}...")

    url = f"https://api.mfapi.in/mf/{scheme_code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        result = response.json()

        if not result.get("data"):
            print("No NAV data available.")
            continue

        # Get actual API metadata
        meta = result["meta"]

        actual_name = meta["scheme_name"]
        actual_code = meta["scheme_code"]

        print("Expected Fund:", fund_name)
        print("Actual Fund:", actual_name)
        print("Actual Code:", actual_code)

        # Load NAV data
        df = pd.DataFrame(result["data"])

        df["date"] = pd.to_datetime(
            df["date"],
            format="%d-%m-%Y",
            errors="coerce"
        )

        df["nav"] = pd.to_numeric(
            df["nav"],
            errors="coerce"
        )

        # Use actual API name and code
        df["fund_name"] = actual_name
        df["scheme_code"] = actual_code

        # Save individual CSV
        output_file = RAW_DIR / f"{fund_name}_nav.csv"
        df.to_csv(output_file, index=False)

        all_nav.append(df)

        print("Rows:", len(df))
        print("Saved:", output_file)

        if fund_name.lower().replace("_", " ") not in actual_name.lower():
            print("WARNING: Scheme name mismatch!")

    except Exception as e:
        print(f"Error fetching {fund_name}: {e}")

# Combine all NAV data
if all_nav:

    combined_nav = pd.concat(
        all_nav,
        ignore_index=True
    )

    combined_nav.to_csv(
        RAW_DIR / "combined_live_nav.csv",
        index=False
    )

    print("\nCombined NAV Shape:", combined_nav.shape)

print("\nNAV fetching completed!")
