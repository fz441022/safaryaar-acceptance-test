print("🔵 Testing origin filter...")

try:
    origin_filter = wait.until(
        EC.presence_of_element_located((By.XPATH, "//label[contains(text(),'تهران')]"))
    )
    assert origin_filter.is_displayed()
    print("✅ Origin filter exists")

except:
    raise AssertionError("❌ Origin filter not found")
