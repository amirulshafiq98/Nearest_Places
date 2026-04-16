import time
import requests


def populate_coordinates(collated_list):
    """
    Call API to get coordinates based on postal code.
    Uses in-memory caching so repeated postal codes
    do not trigger repeated API calls in the same run.
    """
    cache = {}

    for row in collated_list:
        postal_code = row["Postal Code"]

        # Step 1: check if we already looked up this postal code
        if postal_code in cache:
            row["Latitude"] = cache[postal_code]["Latitude"]
            row["Longitude"] = cache[postal_code]["Longitude"]
            continue

        # Step 2: if not in cache, call the API
        url = (
            "https://www.onemap.gov.sg/api/common/elastic/search"
            f"?searchVal={postal_code}&returnGeom=Y&getAddrDetails=Y"
        )

        try:
            response = requests.get(url, timeout=10)
            data = response.json()
            time.sleep(0.3)

            if data["found"] > 0:
                result = data["results"][0]

                latitude = float(result["LATITUDE"])
                longitude = float(result["LONGITUDE"])
            else:
                latitude = None
                longitude = None

        except Exception as e:
            print(f"  Error fetching {postal_code}: {e}")
            latitude = None
            longitude = None

        # Step 3: save result into cache
        cache[postal_code] = {
            "Latitude": latitude,
            "Longitude": longitude
        }

        # Step 4: write result into current row
        row["Latitude"] = latitude
        row["Longitude"] = longitude

    return collated_list