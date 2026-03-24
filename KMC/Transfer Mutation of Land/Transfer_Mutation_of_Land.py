from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# ---- Setup ----
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.maximize_window()
driver.get("https://customer-demo.business.gos.pk/login")
wait = WebDriverWait(driver, 30)

# ------ Login ------------------------------------------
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

# # # ---- Navigate through options ----
# try:
#     # Navigate to Application
#     wait.until(EC.element_to_be_clickable((By.XPATH,"//a[contains(text(), ' Departments ')]"))).click()
#     wait.until(EC.element_to_be_clickable((By.XPATH,"//span[contains(text(),'Karachi Metropolitan Corporation')]"))).click()
#     wait.until(EC.element_to_be_clickable((By.XPATH,"//span[contains(text(),'Transfer  Mutation of Land')]"))).click()
#     wait.until(EC.element_to_be_clickable((By.XPATH,"//span[contains(text(),' Registration ')]"))).click()
#     wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(text(),'Apply Now')]"))).click()
# except Exception as e:
#     print("❌ Navigation failed:", e)
#     driver.quit()
#     raise SystemExit

# time.sleep(3)

# # # -----------------------------Application Start-----------------------------------------------------
# wait.until(EC.visibility_of_element_located((By.XPATH, "//input[contains(@placeholder,'Enter First Name')]"))).send_keys("Rashid")
# wait.until(EC.visibility_of_element_located((By.XPATH, "//input[contains(@placeholder,'Enter Last Name')]"))).send_keys("Minhaj")
# wait.until(EC.visibility_of_element_located((By.XPATH, "//input[contains(@placeholder,'Example@example.com')]"))).send_keys("test@gmail.com")
# wait.until(EC.visibility_of_element_located((By.XPATH, "//input[contains(@placeholder,'XXXXX-XXXXXXX-X')]"))).send_keys("78978-9798798-9")
# wait.until(EC.visibility_of_element_located((By.XPATH, "//input[contains(@placeholder,'+92XXXXXXXXXX')]"))).send_keys("3021980743")
# # ----------------------------------Postal address--------------------------------------
# wait.until(EC.visibility_of_element_located((By.XPATH, "//input[contains(@placeholder,'Enter Postal Address')]"))).send_keys("Gulshan e iqbal")


# # ----------------------------------Division Dropdown------------------------------------
# try:
#     wait.until(EC.element_to_be_clickable(
#         (By.XPATH, "(//div[contains(@class,'mat-mdc-select-value')])[1]")
#     )).click()
#     wait.until(EC.element_to_be_clickable(
#         (By.XPATH, "//span[text()='Karachi']")
#     )).click()
# except Exception as e:
#     print("Failed to select Division Dropdown:", e)

# # ----------------------------------District Dropdown------------------------------------
# try:
#     wait.until(EC.element_to_be_clickable(
#         (By.XPATH, "(//div[contains(@class,'mat-mdc-select-value')])[2]")
#     )).click()
#     wait.until(EC.element_to_be_clickable(
#         (By.XPATH, "//span[text()='Ghotki']")
#     )).click()
# except Exception as e:
#     print("Dropdown Ghotki failed:", e)

# # ----------------------------------Taluka Dropdown------------------------------------
# try:
#     wait.until(EC.element_to_be_clickable(
#         (By.XPATH, "(//div[contains(@class,'mat-mdc-select-value')])[3]")
#     )).click()
#     wait.until(EC.element_to_be_clickable(
#         (By.XPATH, "//span[text()='Baldia']")
#     )).click()
# except Exception as e:
#     print("Dropdown Baldia failed:", e)

# # ----------------------------------Map-------------------------------
# try:
#     wait.until(EC.element_to_be_clickable(
#         (By.XPATH, "//div[contains(@class,'map-field-wrapper')]")
#     )).click()

#     wait.until(EC.element_to_be_clickable(
#         (By.XPATH, "//button[contains(@class,'submit-button') and normalize-space(text())='Submit']")
#     )).click()
# except Exception as e:
#     print("Map field or Submit button failed:", e)

# # Click Next
# wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(., ' Next ')]"))).click()

# ---------------------------------------------------------------------------------------------------
                                    # Second screen (DOCUMENTS REQUIRED)
# ---------------------------------------------------------------------------------------------------
# ---------- Upload 3 documents ----------
time.sleep(5)

files = [
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_1.png",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_2.pdf",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_3.pdf",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_4.png",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_5.pdf",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_6.pdf",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_7.pdf",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_8.pdf",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_9.pdf",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_10.pdf",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_11.pdf",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_12.pdf",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_13.pdf",
    
]

for i, file_path in enumerate(files, start=1):
    # Directly send file path to the hidden input
    # driver.find_element(By.XPATH, f"(//input[@type='file'])[{i}]" ).send_keys(file_path)
    wait.until(EC.element_to_be_clickable((By.XPATH,"(//input[@type='file'])[{i}]"))).send_keys(file_path)
    print(f"✅ Document {i} uploaded successfully!")


time.sleep(15)

files = [
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_1.png",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_2.pdf",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_3.pdf",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_4.png",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_5.pdf",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_6.pdf",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_7.pdf",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_8.pdf",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_9.pdf",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_10.pdf",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_11.pdf",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_12.pdf",
    r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_13.pdf",
]

# get all file input elements on page
file_inputs = driver.find_elements(By.XPATH, "//input[@type='file']")

for i, file_path in enumerate(files):
    file_inputs[i].send_keys(file_path)
    print(f"✅ Document {i+1} uploaded successfully!")

time.sleep(10)

# ---------------------------------------Submit button------------------------------------------
wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//button[contains(@class,'button-primary') and normalize-space(span)='Submit']")
)).click()
# -------------------------------Yes button--------------------------------
wait.until(EC.element_to_be_clickable(
    (By.XPATH, "//button[contains(@class,'swal2-confirm') and text()='Yes']")
)).click()

print("Application submitted successfully.......")
# -------------------------------Application Submitted-------------------------------
time.sleep(30)