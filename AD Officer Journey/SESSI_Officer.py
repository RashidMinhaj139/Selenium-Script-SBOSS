from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, ElementClickInterceptedException, NoSuchElementException
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# ---- Setup ----
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.maximize_window()
driver.get("https://officer-demo.business.gos.pk/login")
wait = WebDriverWait(driver, 30)

# ------ Login -----------
try:
    wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='XXXXX-XXXXXXX-X']"))).send_keys("1111111111111")
    wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@name='password']"))).send_keys("Agent@123")
    wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(text(),'Login')]"))).click()
    print("✅ Login successful!")
    time.sleep(5)
except Exception as e:
    print(f"❌ Login failed: {e}")
    driver.quit()
    raise SystemExit

# -----------------------------------------------------------------------------
time.sleep(3)
try:
    wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Go Online')]"))).click()
    time.sleep(2)
    wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(text(),'Agriculture Department')]"))).click()
    time.sleep(2)
except Exception:
    print("Not working")

# -----------------------------------------------------------------------------  
Request_Prefix = "AD-2025-12-"

try:
    element = wait.until(EC.presence_of_element_located(
        (By.XPATH, f"//td[starts-with(text(), '{Request_Prefix}')]")
    ))
    element.click()
    print("Request Number verified:", Request_Prefix)
except:
    print("Request Number not verified...")
# ------------------------------------------------------
try:
    wait.until(EC.element_to_be_clickable((By.XPATH, "(//button[contains(text(),'Accept')])[last()]"))).click()
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Yes')]"))).click()
    time.sleep(10)
    print("Accept and Yes is clicked")
except Exception as e:
    print("Accept and Yes is not clicked Failed....")

# ------------------------------------------------------
try:
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Bucket')]"))).click()
    wait.until(EC.element_to_be_clickable(
    (By.XPATH, "(//*[local-name()='svg' and @width='20' and @height='20'])[last()]"))
).click()
    print("Expand application SVG icon is clicked")
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Accept All')]"))).click()
    print("Accept All button is clicked")
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Yes')]"))).click()
    print("GENERAL INFORMATION ,Page-1, accept all")
except Exception as e:
    print("GENERAL INFORMATION Accept Failed....")

# -------------------------------------------Pagination---------------------------------
try:
    wait.until(EC.element_to_be_clickable((By.XPATH, "(//span[contains(@class,'form-button')])[2]"))).click()
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Accept All')]"))).click()
    time.sleep(1)
    print("Accept Allbutton is clicked Page-2")
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Yes')]"))).click()
    print("Focal Person/Owner Details ,Page-2, accept all")
except Exception as e:
    print("Expand application is not clicked")

# --------------------------------------------------------------------------------------

try:
    wait.until(EC.element_to_be_clickable((By.XPATH, "(//span[contains(@class,'form-button')])[3]"))).click()
    time.sleep(1)
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Accept All')]"))).click()
    time.sleep(1)
    print("Accept Allbutton is clicked")
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Yes')]"))).click()
    print("BUSINESS DETAILS ,Page-3,  accept all")
except Exception as e:
    print("Expand application is not clicked")

# --------------------------------------------------------------------------------------

try:
    wait.until(EC.element_to_be_clickable((By.XPATH, "(//span[contains(@class,'form-button')])[4]"))).click()
    time.sleep(1)
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Accept All')]"))).click()
    time.sleep(1)
    print("Accept Allbutton is clicked")
    wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Yes')]"))).click()
    print("BUSINESS DETAILS ,Page-4,  accept all")
except Exception as e:
    print("Expand application is not clicked")

# --------------------------------------------------------------------------------------
time.sleep(5)
try:
    wait.until(EC.element_to_be_clickable((By.XPATH, "(//span[contains(@class,'form-button')])[5]"))).click()
    enable_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@class,'enabled-btn')]")))
    enable_btn.click()
except Exception as e:
    print(f"First input field failed: {e}")


# ------------------------For Office Use fields-------------------------------------

try:
    wait.until(EC.visibility_of_element_located((By.XPATH,"(//input[@formcontrolname='srfieldValue'])[1]"))).send_keys("6654545")
    time.sleep(5)
    wait.until(EC.visibility_of_element_located((By.XPATH,"(//input[@formcontrolname='srfieldValue'])[2]"))).send_keys("Status test")
    time.sleep(5)
    wait.until(EC.visibility_of_element_located((By.XPATH,"(//input[@formcontrolname='srfieldValue'])[3]"))).send_keys("6654545")
    time.sleep(5)
    wait.until(EC.visibility_of_element_located((By.XPATH,"(//input[@formcontrolname='srfieldValue'])[4]"))).send_keys("compsition test")
    time.sleep(5)
except Exception as e:
    print(f"FOR OFFICE USE, page-8: failed with error -> {e}")
    driver.save_screenshot('page8_error.png')


# ---------------------------------------------------------------------

try:
    wait.until(EC.element_to_be_clickable((By.XPATH, "//div[contains(text(),'View More')]"))).click()
    wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Process Request')]"))).click()
    wait.until(EC.element_to_be_clickable((By.XPATH, "//label[contains(@class,'form-check-label') and normalize-space(text())='Complete']"))).click()
    # Wait for the dropdown to be clickable and click it
    dropdown = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//div[contains(@class,'mat-select-trigger') and .//span[contains(text(),'Select a Certificate Status')]]")
    ))
    dropdown.click()

    # Wait for the option 'Approve' to appear and click it
    option = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//span[contains(@class,'mat-option-text') and normalize-space(text())='Approve']")
    ))
    option.click()
    remarks_textarea = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//textarea[@formcontrolname='remarks']")
    ))

    # Clear any existing text and enter new text
    remarks_textarea.clear()
    remarks_textarea.send_keys("This is a test remark.")
    
    # Wait for the "Preview Certificate" button to be clickable and click it
    preview_button = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//button[contains(@class,'preview-certificate-btn') and normalize-space(text())='Preview Certificate']")
    ))
    preview_button.click()
    time.sleep(5)
    second_close = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "(//div[@class='close-modal'])[2]")
    ))
    second_close.click()
    # Wait for the "Complete" button to be clickable and click it
    complete_button = wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//button[contains(@class,'bg-btn-primary') and normalize-space(text())='Complete']")
    ))
    complete_button.click()
    wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(text(),'Yes')]"))).click()
    print("FOR OFFICE USE, page-8: accepted all successfully")
except Exception as e:
    print(f"FOR OFFICE USE, page-8: failed with error -> {e}")
    driver.save_screenshot('page8_error.png')

finally:
    time.sleep(30)
