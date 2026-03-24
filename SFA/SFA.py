from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

# ---- Setup ----
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.maximize_window()
driver.get("https://customer-demo.business.gos.pk/login")
wait = WebDriverWait(driver, 30)

# ------ Login -----------
try:
    wait.until(EC.visibility_of_element_located((By.ID, "cnic"))).send_keys("42401-2788401-7")
    wait.until(EC.visibility_of_element_located((By.NAME, "password"))).send_keys("Rashid@139")
    wait.until(EC.element_to_be_clickable((By.ID, "chatbot"))).click()
    time.sleep(20)
    wait.until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(),"Sign In")]'))).click()
    print("✅ Login successful!")
    time.sleep(5)
except Exception as e:
    print(f"❌ Login failed: {e}")
    driver.quit()
    raise SystemExit


# ---- Navigate through options ----
try:
    # -------------------------Navigate to Application-------------------------
    wait.until(EC.element_to_be_clickable((By.XPATH,"//a[ contains(text(), ' Departments ')  ]"))).click()
    wait.until(EC.element_to_be_clickable((By.XPATH,"//span[contains(text(),'Sindh Food Authority')] "))).click()
    wait.until(EC.element_to_be_clickable((By.XPATH,"//span[contains(text(),'Registration and Licensing of Food Business Operator')] "))).click()
    wait.until(EC.element_to_be_clickable((By.XPATH,"//span[contains(text(),' Registration ')] "))).click()
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(text(),'Apply Now')] "))).click()

except Exception as e:
    print("❌ Navigation failed:", e)
    driver.quit()
    raise SystemExit

# ---- Form Fields ----
wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter Name']"))).send_keys("Rashid Minhaj")
wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='XXXXX-XXXXXXX-X']"))).send_keys("42101-1234567-1")
wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='+92XXXXXXXXXX']"))).send_keys("+923021980743")
wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter Name of Food Business']"))).send_keys("Al-Madina Foods")
wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter Nature of Business']"))).send_keys("Food Manufacturing")
wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter Owner Name']"))).send_keys("Rashid Minhaj")

# ---------Dropdown 1----------
try:
    dropdown = wait.until(EC.element_to_be_clickable((
        By.XPATH, "//div[contains(@class,'mat-mdc-select-trigger')]")))
    dropdown.click()
    print("Dropdown opened")
    time.sleep(1)
    # --- Select the option ---
    option = wait.until(EC.element_to_be_clickable((
        By.XPATH, "//span[contains(@class,'mdc-list-item__primary-text') and contains(text(),'Margarine Banaspati')]"
    )))
    option.click()
    print("Dropdown option selected")

    
# ---------Dropdown 2----------
    dropdown2 = wait.until(EC.element_to_be_clickable((
        By.XPATH, "(//div[contains(@class,'mat-mdc-select-trigger')])[2]"
    )))
    dropdown2.click()
    print("Second dropdown opened")
    time.sleep(1)

    # --- Select the option ---
    option2 = wait.until(EC.element_to_be_clickable((
        By.XPATH, "//span[contains(@class,'mdc-list-item__primary-text') and contains(text(),'Fruit And Vegetable Shops')]"
    )))
    option2.click()
    print("Second dropdown option selected")

    wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter Postal Address']"))).send_keys("123 Main Street, Karachi")
    
# ---------Dropdown 3 ----------
    dropdown3 = wait.until(EC.element_to_be_clickable((
        By.XPATH, "(//div[contains(@class,'mat-mdc-select-trigger')])[3]"
    )))
    dropdown3.click()
    print("Third dropdown opened")
    time.sleep(1)

    # --- Select the option ---
    option3 = wait.until(EC.element_to_be_clickable((
        By.XPATH, "//span[contains(@class,'mdc-list-item__primary-text') and contains(text(),'Karachi')]"
    )))
    option3.click()
    print("Third dropdown option selected")


# ---------Dropdown 4 ----------

    dropdown4 = wait.until(EC.element_to_be_clickable((
        By.XPATH, "(//div[contains(@class,'mat-mdc-select-trigger')])[4]"
    )))
    dropdown4.click()
    print("Fourth dropdown opened")
    time.sleep(1)

    # --- Select the option ---
    option4 = wait.until(EC.element_to_be_clickable((
        By.XPATH, "//span[contains(@class,'mdc-list-item__primary-text') and contains(text(),'Karachi South')]"
    )))
    option4.click()
    print("Fourth dropdown option selected")

# ---------Dropdown 5 ----------

    dropdown5 = wait.until(EC.element_to_be_clickable((
        By.XPATH, "(//div[contains(@class,'mat-mdc-select-trigger')])[5]"
    )))
    dropdown5.click()
    print("Fifth dropdown opened")
    time.sleep(1)

    # --- Select the option ---
    option5 = wait.until(EC.element_to_be_clickable((
        By.XPATH, "//span[contains(@class,'mdc-list-item__primary-text') and contains(text(),'Civil Line')]"
    )))
    option5.click()
    print("Fifth dropdown option selected")
except Exception as e:
    print("Dropdown selection failed:", e)
    # ---- Postal Address ----

# ---- Map and Submit ----
wait.until(EC.element_to_be_clickable((By.XPATH, "//div[contains(@class, 'map-field-wrapper')]"))).click()
wait.until(EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Submit']"))).click()
print("✅ Form submitted successfully!")

time.sleep(10)

