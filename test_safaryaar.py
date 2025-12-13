from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

options = Options()
options.add_argument("--headless")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=options)

print("🔵 Opening Safaryaar website...")
driver.get("https://safaryaar.com/")
time.sleep(5)

# ✅ Acceptance Check 1: Page title
assert driver.title != "", "❌ Page title is empty"
print("✅ Page title check passed")

# ✅ Acceptance Check 2: Search input exists
inputs = driver.find_elements(By.TAG_NAME, "input")
assert len(inputs) > 0, "❌ No input fields found on page"
print("✅ Search input exists")

print("🎉 ACCEPTANCE TEST PASSED: Safaryaar homepage works correctly")

driver.quit()
