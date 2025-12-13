
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

wait = WebDriverWait(driver, 15)

print("🔵 Checking Airline filter...")

try:
    airline_filter = wait.until(
        EC.presence_of_element_located((By.XPATH, "//label[contains(text(),'ایرلاین')]"))
    )
    assert airline_filter.is_displayed()
    print("✅ Airline filter exists")

except:
    raise AssertionError("❌ Airline filter not found")
