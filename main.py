import pandas as pd
import requests
import time
import pandas as pd
# Alex, this is a barebones code to download all data from north carolina
# Here are your resources: I will leave it as an exercise to you to get the rest
# Court Codes for CourtListener: https://www.courtlistener.com/help/api/jurisdictions/
# Here is how you can get free access to the API: https://www.courtlistener.com/help/api/rest/#authentication
# Available fields are in https://www.courtlistener.com/help/search-operators/#fielded-queries-fieldname-term

nc_court_codes = (
    "nced ncmd ncwd nceb ncmb ncwb nc ncctapp ncsuperct ncbizct ncworkcompcom"
)

start_date = "01/01/2001"
end_date = "12/31/2024"

API_TOKEN = ""  # When you enter your authentication token, DO NOT SHARE IT! DO NOT PUBLISH IT! DO NOT SHARE IT EVEN WITH YOUR CLOSEST FRIENDS!
BASE_URL = "https://www.courtlistener.com/api/rest/v4/search/"
QUERY_PARAMS = {
    # "q": "type:dissent",  # Filters only to dissent, if you want to get dissent opinions, you can uncomment this line
    "type": "o",
    "order_by": "score desc",
    "stat_Published": "on",
    "filed_after": start_date,
    "filed_before": end_date,
    "court": nc_court_codes,
    "page_size": 100,
}

HEADERS = {"Authorization": f"Token {API_TOKEN}"}


def fetch_all():
    all_results = []
    url = BASE_URL
    params = QUERY_PARAMS.copy()

    while url:
        resp = requests.get(url, headers=HEADERS, params=params)
        resp.raise_for_status()
        data = resp.json()

        results = data.get("results", [])
        print(results[0].keys())
        all_results.extend(results)
        print(f"Fetched {len(results)} results (total = {len(all_results)})")

        # Get next URL and clear params (next URL is complete)
        url = data.get("next")
        params = {}  # params already in next URL

        if not url:
            print("No more pages.")
            break

        time.sleep(0.5)

    return all_results


if __name__ == "__main__":
    opinions = fetch_all()
    df = pd.DataFrame(data=opinions)
    print(df.head())
    print(df.nunique())
    print(df.columns)
    df.to_csv("my_north_carolina_dataset.csv")
    print("Done. Total fetched:", len(opinions))
