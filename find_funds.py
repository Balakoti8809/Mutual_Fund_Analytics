
import requests
import pandas as pd

BASE_URL = "https://api.mfapi.in/mf"

funds = [
    "HDFC Top 100",
    "SBI Blue Chip",
    "ICICI Prudential Large Cap",
    "Nippon India Large Cap",
    "Axis Bluechip",
    "Kotak Bluechip"
]

all_schemes = []
offset = 0
limit = 1000

print("Downloading MFAPI scheme master...")

while True:
    response = requests.get(
        BASE_URL,
        params={"limit": limit, "offset": offset},
        timeout=60
    )
    response.raise_for_status()

    batch = response.json()

    if not batch:
        break

    all_schemes.extend(batch)
    print("Downloaded:", len(all_schemes))

    offset += limit

    if len(batch) < limit:
        break

df = pd.DataFrame(all_schemes)

print("\nTotal schemes:", len(df))

# Search matching funds
for fund in funds:

    print("\n" + "=" * 60)
    print("SEARCH:", fund)
    print("=" * 60)

    mask = df["schemeName"].str.contains(
        fund,
        case=False,
        regex=False,
        na=False
    )

    matches = df[mask]

    # Prefer Direct Plan - Growth
    preferred = matches[
        matches["schemeName"].str.contains(
            "Direct Plan", case=False, na=False
        )
        &
        matches["schemeName"].str.contains(
            "Growth", case=False, na=False
        )
    ]

    if not preferred.empty:
        print(preferred.to_string(index=False))
    else:
        print("No exact Direct Growth match.")
        print(matches.head(15).to_string(index=False))

# Save complete scheme list
df.to_csv(
    "data/processed/mfapi_scheme_master.csv",
    index=False
)

print("\nScheme master saved successfully!")
