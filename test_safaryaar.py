from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

wait = WebDriverWait(driver, 20)

print("🔵 Opening Georgia tour page...")
driver.get("https://safaryaar.com/tour/georgia")
time.sleep(5)

# ---------- 5. Filter: price ----------
print("🔵 Checking price filter...")
price_filter = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//label[contains(text(),'قیمت')]")
))
price_filter.click()
print("✅ Price filter can be clicked")

print("🎉 Georgia tour acceptance test passed!")
