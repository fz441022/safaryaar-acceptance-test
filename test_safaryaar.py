from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

wait = WebDriverWait(driver, 20)

print("🔵 Opening Georgia tour page...")
driver.get("https://safaryaar.com/tour/georgia")
time.sleep(5)

# ---------- 1. Page title ----------
assert driver.title != "", "❌ Page title is empty"
print("✅ Page loaded with title")

# ---------- 2. At least one tour exists ----------
tours = driver.find_elements(By.CLASS_NAME, "tour-item")
assert len(tours) > 0, "❌ No tours found"
print(f"✅ {len(tours)} tours found")

# ---------- 3. Filter: duration ----------
print("🔵 Checking duration filter...")
duration_filter = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//label[contains(text(),'مدت اقامت')]")
))
duration_filter.click()
print("✅ Duration filter can be clicked")

# ---------- 4. Filter: transport type ----------
print("🔵 Checking transport filter...")
transport_filter = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//label[contains(text(),'هوایی')]")
))
transport_filter.click()
print("✅ Transport filter can be clicked")

# ---------- 5. Filter: price ----------
print("🔵 Checking price filter...")
price_filter = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//label[contains(text(),'قیمت')]")
))
price_filter.click()
print("✅ Price filter can be clicked")

print("🎉 Georgia tour acceptance test passed!")
