print("🔵 Checking Price filter...")

try:
    price_filter = wait.until(
        EC.presence_of_element_located((By.XPATH, "//label[contains(text(),'قیمت')]"))
    )
    assert price_filter.is_displayed()
    print("✅ Price filter exists")

except:
    raise AssertionError("❌ Price filter not found")
