# Import requests
import requests, time
from fetch_playwright import fetch_page

url = "https://www.cars.com/shopping/results/?stock_type=used&zip=60453&maximum_distance=50"

html = fetch_page(url, headless=False)

if html:
    print("SUCCESS:", len(html))
else:
    print("FAILED")