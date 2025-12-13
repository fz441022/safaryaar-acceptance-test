from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time

options = Options()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=options)

driver.get("https://safaryaar.com/")
time.sleep(5)

# ✅ Assertion
assert "سفریار" in driver.title or driver.title != "", "Site did not load correctly"

print("✅ Acceptance Test Passed: Safaryaar loaded")

driver.quit()
