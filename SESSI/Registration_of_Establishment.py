import unittest
import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import TimeoutException
from webdriver_manager.chrome import ChromeDriverManager
import HtmlTestRunner


class TestRegistration(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        service = Service(ChromeDriverManager().install())
        cls.driver = webdriver.Chrome(service=service)
        cls.driver.maximize_window()
        cls.wait = WebDriverWait(cls.driver, 30)

        cls.screenshot_dir = os.path.join(os.getcwd(), "Screenshots")
        if not os.path.exists(cls.screenshot_dir):
            os.makedirs(cls.screenshot_dir)

    def take_screenshot(self, name):
        path = os.path.join(self.screenshot_dir, f"{name}.png")
        self.driver.save_screenshot(path)
        return path

    def test_registration(self):
        driver = self.driver
        wait = self.wait

        # ----------------- LOGIN -----------------
        try:
            driver.get("https://customer-demo.business.gos.pk/login")
            wait.until(EC.visibility_of_element_located((By.ID, "cnic"))).send_keys("42401-2788401-7")
            wait.until(EC.visibility_of_element_located((By.NAME, "password"))).send_keys("Rashid@139")
            wait.until(EC.element_to_be_clickable((By.ID, "chatbot"))).click()
            time.sleep(5)
            wait.until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(),"Sign In")]'))).click()
            print("Login successful!")
            time.sleep(2)
        except Exception as e:
            self.take_screenshot("login_failure")
            self.fail(f"Login failed: {e}")

        # ----------------- NAVIGATE TO APPLICATION -----------------
        try:
            time.sleep(2)
            wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(), ' Departments ')]"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(text(),'Sindh Employee Social Security Institution')]"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(text(),'Registration of Establishment')]"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(text(),' Registration ')]"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Apply Now')]"))).click()
        except Exception as e:
            self.take_screenshot("navigate_failure")
            self.fail(f"Navigation failed: {e}")

        # ----------------- FIRST SCREEN -----------------
        time.sleep(5)
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter Name']"))).send_keys("Fareed")
            wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter Middle Name']"))).send_keys("Ahmed")
            wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter Last Name']"))).send_keys("Fareed Ahmed third")
            wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter Father/Husband Name']"))).send_keys("Fareed Ahmed third")
            wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='XXXXX-XXXXXXX-X']"))).send_keys("12345-1234567-8")
            wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='+92XXXXXXXXXX']"))).send_keys("1234567898")
            wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='021-XXXXXXXX']"))).send_keys("021-12345678")
            wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Example@example.com']"))).send_keys("test@gmail.com")

            # DropDown-1
            wait.until(EC.element_to_be_clickable((By.XPATH, "//div[contains(@class,'mat-mdc-select-value')]"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(@class,'mdc-list-item__primary-text') and normalize-space()='Karachi']"))).click()

            # DropDown-2
            wait.until(EC.element_to_be_clickable((By.XPATH, "(//div[contains(@class,'mat-mdc-select-value')])[2]"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(@class,'mdc-list-item__primary-text') and normalize-space()='Badin']"))).click()

            # DropDown-3
            wait.until(EC.element_to_be_clickable((By.XPATH, "(//div[contains(@class,'mat-mdc-select-value')])[3]"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(@class,'mdc-list-item__primary-text') and normalize-space()='Clifton']"))).click()

            # Map
            wait.until(EC.element_to_be_clickable((By.XPATH, "//div[contains(@class,'map-field-wrapper ng-star-inserted')]"))).click()
            time.sleep(2)
            wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@class,'submit-button mt-2 mb-2 border-12 ng-star-inserted')]"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(., ' Next ')]"))).click()
        except Exception as e:
            self.take_screenshot("first_screen_failure")
            self.fail(f"First screen failed: {e}")

        # ----------------- SECOND SCREEN -----------------
        time.sleep(5)
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@placeholder='First Name']"))).send_keys("Fareed")
            wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@placeholder='Last Name']"))).send_keys("Fareed Ahmed")
            wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@placeholder='XXXXX-XXXXXXX-X']"))).send_keys("44344-6756756-8")
            wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@placeholder='+92XXXXXXXXXX']"))).send_keys("3021980743")
            wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@placeholder='Example@example.com']"))).send_keys("test@gmail.com")
            wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(., ' Next ')]"))).click()
        except Exception as e:
            self.take_screenshot("second_screen_failure")
            self.fail(f"Second screen failed: {e}")

        # ----------------- THIRD SCREEN (BUSINESS DETAILS) -----------------
        try:
            wait.until(EC.element_to_be_clickable((By.XPATH,"//div[contains(@class,'mat-mdc-select-value')]"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH,"//span[contains(text(),'Other')]"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(., ' Next ')]"))).click()
        except Exception as e:
            self.take_screenshot("third_screen_failure")
            print("Failed at 3rd page")

        

        # ----------------- FOURTH SCREEN (BRANCH OFFICE DETAIL) -----------------
        time.sleep(3)
        try:
            wait.until(EC.element_to_be_clickable((By.XPATH,"//div[contains(@class,'mat-mdc-select-value')]"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH,"//span[contains(text(),'No')]"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(., ' Next ')]"))).click()
        except Exception as e:
            self.take_screenshot("fourth_screen_failure")
            print("Failed at 4th page")

        

        # ----------------- FIFTH SCREEN (EMPLOYEES DETAILS) -----------------
        time.sleep(3)
        try:
            wait.until(EC.visibility_of_element_located((By.XPATH,"//input[contains(@class,'ng-untouched ng-pristine ng-valid ng-star-inserted')]"))).send_keys("2")
            time.sleep(1)
            wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@placeholder='No. of Females']"))).send_keys("3")
            time.sleep(1)
            wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@placeholder='Enter No. of Males']"))).send_keys("4")
            time.sleep(1)
            wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@placeholder='Enter No. of Females']"))).send_keys("5")
            time.sleep(1)

            select_dropdown = wait.until(EC.visibility_of_element_located((By.XPATH, "//span[contains(text(),' Are Any Members Employeed? ')]")))
            driver.execute_script("arguments[0].scrollIntoView(true);", select_dropdown)
            time.sleep(2)

            wait.until(EC.element_to_be_clickable((By.XPATH,"//div[@class='mat-mdc-select-value']"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH,"//span[@class='mdc-list-item__primary-text' and text()='No']"))).click()
            time.sleep(1)
            wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@type='text' and @pattern='^[0-9]+$']"))).send_keys("7")
            wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(., ' Next ')]"))).click()
        except Exception as e:
            self.take_screenshot("fifth_screen_failure")
            print("Failed at 5th screen")

        # ----------------- DOCUMENTS REQUIRED SCREEN -----------------
        # try:
        #     first_input = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='file']")))
        #     first_input.send_keys("C:\\Users\\Synergates-PC\\Downloads\\upload_doc1.png")
        #     time.sleep(2)

        #     second_input = wait.until(EC.presence_of_element_located((By.XPATH, "//input[@type='file']")))
        #     second_input.send_keys("C:\\Users\\Synergates-PC\\Downloads\\upload_doc2.png")
        #     time.sleep(2)

        #     wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(., ' Next ')]"))).click()
        # except Exception as e:
        #     self.take_screenshot("documents_failure")
        #     print("Documents Failed to upload")
        time.sleep(3)
        files = [
            r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_1.png",
            r"C:\Users\Synergates-PC\Downloads\DocumentsUpload\doc_4.png",
            ]

        for i, file_path in enumerate(files, start=1):
            # Directly send file path to the hidden input
            wait.until(EC.presence_of_element_located((By.XPATH,f"(//input[@type='file'])[{i}]"))).send_keys(file_path)
            print(f" Document {i} uploaded successfully!")
        
        
        wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(., ' Next ')]"))).click()


        # ----------------- CONFIRMATION SCREEN -----------------
        time.sleep(3)
        try:
            wait.until(EC.element_to_be_clickable((By.XPATH,"//div[@class='mat-mdc-select-value']"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH,"//span[contains(text(),'Clifton Defence Directorate')]"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(.,' Submit ')]"))).click()
            actions = ActionChains(driver)
            actions.send_keys(Keys.ENTER).perform()
            print("Application submitted")
        except Exception as e:
            self.take_screenshot("confirmation_failure")
            print("Application submission Failed")

        time.sleep(3)


    # @classmethod
    # def tearDownClass(cls):
    #     cls.driver.quit()



# -----------------this is report generation part--------------------------
if __name__ == "__main__":
    output_dir = os.path.join(os.getcwd(), "Reports")
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    unittest.main(
        testRunner=HtmlTestRunner.HTMLTestRunner(
            output=output_dir,
            report_title="SBOSS Registration Test Report",
            combine_reports=True,
            add_timestamp=True
        ),
        verbosity=2
    )
