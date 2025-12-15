# Import Playwright
from playwright.sync_api import sync_playwright

def fetch_page(url, headless = False):

    with sync_playwright() as p:
        browser = p.chromium.launch(headless = headless)
        context = browser.new_context()
        page = context.new_page()

        try:
            page.goto(url, wait_until = "domcontentloaded", timeout = 30000)

            # Scan the HTML for vehicle details
            page.wait_for_selector("a[href*='vehicledetail']", state="attached", timeout=30000)

            # Load the html content
            html = page.content()

        except TimeoutError:
            print("Fetch failed: listings never loaded")
            html = None

        except Exception as e:
            print(f'Playwright fetch has failed: {e}')
            html = None
        
        finally:
            browser.close()

        return html