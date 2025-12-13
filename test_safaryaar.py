from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

wait = WebDriverWait(driver, 20)

print("🔵 Testing stay duration filter...")

try:
    stay_filter = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'۴ روز')]"))
    )
    stay_filter.click()
    print("✅ Stay duration filter is clickable and works")

except:
    raise AssertionError("❌ Stay duration filter does not work")
