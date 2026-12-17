
import requests
import pandas as pd

funds = [
    "HDFC Top 100",
    "SBI Bluechip",
    "ICICI Prudential Bluechip",
    "Nippon India Large Cap",
    "Axis Bluechip",
    "Kotak Bluechip"
]

results = []

for fund in funds:

    print("\nSearching:", fund)

    url = "https://api.mfapi.in/mf/search"

    try:
        response = requests.get(
            url,
            params={"q": fund},
            timeout=30
        )

        response.raise_for_status()
        data = response.json()

        for item in data[:10]:

            code = item.get("schemeCode", item.get("scheme_code"))
            name = item.get("schemeName", item.get("scheme_name"))

            print("Code:", code)
            print("Name:", name)

            results.append({
                "expected_fund": fund,
                "scheme_code": code,
                "scheme_name": name
            })

    except Exception as e:
        print("Error:", e)

# Save search results
df = pd.DataFrame(results)

df.to_csv(
    "data/processed/scheme_code_search.csv",
    index=False
)

print("\nSearch completed!")
print("Results saved to data/processed/scheme_code_search.csv")
