from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel="chrome", headless=False)
    page = browser.new_page(viewport={"width": 1366, "height": 768})

    page.goto("https://www.cricbuzz.com/", wait_until="domcontentloaded")

    # Click the "Live Scores" navigation link and wait for navigation
    with page.expect_navigation(wait_until="load", timeout=45000):
        page.get_by_role("link", name="Live Scores", exact=False).first.click()

    # Brief pause for dynamic score widgets to render
    page.wait_for_timeout(2000)

    # Take the screenshot
    page.screenshot(path="cricbuzz_live_scores.png", full_page=False, timeout=60000)

    # Keep the browser open until you press Enter in the terminal
    input("Screenshot saved. Press Enter in the terminal to close the browser...")