import unittest
import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from selenium.common.exceptions import TimeoutException
from webdriver_manager.chrome import ChromeDriverManager
import HtmlTestRunner


class TestSBOSSRegistration(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        # Screenshot directory
        cls.screenshot_dir = os.path.join(os.getcwd(), "Screenshots")
        if not os.path.exists(cls.screenshot_dir):
            os.makedirs(cls.screenshot_dir)

        # Customer browser
        cls.customer_service = Service(ChromeDriverManager().install())
        cls.customer_driver = webdriver.Chrome(service=cls.customer_service)
        cls.customer_driver.maximize_window()
        cls.customer_wait = WebDriverWait(cls.customer_driver, 30)

        # Officer browser (will initialize later)
        cls.officer_driver = None
        cls.officer_wait = None

        # To store dynamic request number
        cls.copied_request_number = None

    @classmethod
    def tearDownClass(cls):
        if cls.customer_driver:
            cls.customer_driver.quit()
        if cls.officer_driver:
            cls.officer_driver.quit()

    def take_screenshot(self, name, driver=None):
        if driver is None:
            driver = self.customer_driver
        path = os.path.join(self.screenshot_dir, f"{name}.png")
        driver.save_screenshot(path)
        return path

    def test_customer_registration(self):
        driver = self.customer_driver
        wait = self.customer_wait
        try:
            driver.get("https://customer-demo.business.gos.pk/login")

            # Login
            wait.until(EC.visibility_of_element_located((By.ID, "cnic"))).send_keys("42401-2788401-7")
            wait.until(EC.visibility_of_element_located((By.NAME, "password"))).send_keys("Rashid@139")
            wait.until(EC.element_to_be_clickable((By.ID, "chatbot"))).click()
            time.sleep(20)
            wait.until(EC.element_to_be_clickable((By.XPATH, '//button[contains(text(),"Sign In")]'))).click()
            print("Login successful!")

            # Navigate to Departments
            wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(.,' Departments ') and normalize-space()='Departments']"))).click()

            # Navigate to Application
            wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(text(),'Agriculture Department')]"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(text(),'Registration for Product License for Fertilizer Micronutrients')]"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH,"//span[normalize-space()='Registration' and @class='category-name']"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(text(),'Apply Now')]"))).click()

            # Fill form-1
            wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter First Name']"))).send_keys("John")
            wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter Last Name']"))).send_keys("Doe")
            wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder=\"Enter Father's Name\"]"))).send_keys("Ali")
            wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='XXXXX-XXXXXXX-X']"))).send_keys("42401-2788401-7")
            wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='+92XXXXXXXXXX']"))).send_keys("3001234567")
            wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter Email']"))).send_keys("test@example.com")
            wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='XXXXX-X']"))).send_keys("75600-1")
            wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter Name of Comany']"))).send_keys("Synergates Pvt Ltd")
            wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter Brand Name ']"))).send_keys("TEST BRAND")
            wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter Postal Address']"))).send_keys("House No. 123, Street 4, Karachi")

            # Submit
            submit_btn = wait.until(EC.element_to_be_clickable((By.XPATH,"//button[.//span[normalize-space()='Submit']]")))
            driver.execute_script("arguments[0].scrollIntoView(true);", submit_btn)
            submit_btn.click()
            time.sleep(3)

            # Fetch dynamic request number
            element = wait.until(EC.visibility_of_element_located((By.XPATH, "(//td[contains(@class,'cdk-column-requestNumber')])[1]")))
            self.copied_request_number = element.text
            print("Request Number captured:", self.copied_request_number)

        except Exception as e:
            self.take_screenshot("customer_failure")
            self.fail(f"Customer registration failed: {e}")

    def test_officer_approval(self):
        if not self.copied_request_number:
            self.fail("No request number captured from customer portal. Cannot proceed.")

        # Initialize officer browser
        self.officer_service = Service(ChromeDriverManager().install())
        self.officer_driver = webdriver.Chrome(service=self.officer_service)
        self.officer_driver.maximize_window()
        self.officer_wait = WebDriverWait(self.officer_driver, 30)

        driver = self.officer_driver
        wait = self.officer_wait

        try:
            driver.get("https://officer-demo.business.gos.pk/login")

            # Officer login
            wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='XXXXX-XXXXXXX-X']"))).send_keys("1111111111111")
            wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@name='password']"))).send_keys("Agent@123")
            wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(text(),'Login')]"))).click()
            print("Officer login successful!")
            time.sleep(5)

            # Go online
            wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Go Online')]"))).click()
            time.sleep(2)
            wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(text(),'Agriculture Department')]"))).click()
            time.sleep(2)

            # Open request
            element = wait.until(EC.presence_of_element_located((By.XPATH, f"//td[starts-with(text(), '{self.copied_request_number}')]")))
            element.click()
            print("Request Number verified:", self.copied_request_number)

            # Accept initial request
            wait.until(EC.element_to_be_clickable((By.XPATH, "(//button[contains(text(),'Accept')])[last()]"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Yes')]"))).click()
            time.sleep(2)

            # Expand bucket & Accept All
            wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Bucket')]"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH, "(//*[local-name()='svg' and @width='20' and @height='20'])[last()]"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Accept All')]"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Yes')]"))).click()
            print("GENERAL INFORMATION accepted all!")

            # Pagination for next pages
            for page in range(2, 6):
                wait.until(EC.element_to_be_clickable((By.XPATH, f"(//span[contains(@class,'form-button')])[{page}]"))).click()
                time.sleep(1)
                wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Accept All')]"))).click()
                wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Yes')]"))).click()
                print(f"Page-{page} accepted all successfully!")

            # Process Request
            wait.until(EC.element_to_be_clickable((By.XPATH, "//div[contains(text(),'View More')]"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(text(),'Process Request')]"))).click()
            wait.until(EC.element_to_be_clickable((By.XPATH, "//label[contains(@class,'form-check-label') and normalize-space(text())='Complete']"))).click()

            # Select Approve
            dropdown = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[contains(@class,'mat-select-trigger') and .//span[contains(text(),'Select a Certificate Status')]]")))
            dropdown.click()
            option = wait.until(EC.element_to_be_clickable((By.XPATH, "//span[contains(@class,'mat-option-text') and normalize-space(text())='Approve']")))
            option.click()

            # Remarks
            remarks_textarea = wait.until(EC.element_to_be_clickable((By.XPATH, "//textarea[@formcontrolname='remarks']")))
            remarks_textarea.clear()
            remarks_textarea.send_keys("Approved by automation test.")

            # Preview & Complete
            preview_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@class,'preview-certificate-btn') and normalize-space(text())='Preview Certificate']")))
            preview_button.click()
            time.sleep(5)
            second_close = wait.until(EC.element_to_be_clickable((By.XPATH, "(//div[@class='close-modal'])[2]")))
            second_close.click()
            complete_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[contains(@class,'bg-btn-primary') and normalize-space(text())='Complete']")))
            complete_button.click()
            wait.until(EC.element_to_be_clickable((By.XPATH,"//button[contains(text(),'Yes')]"))).click()
            print("Officer approval completed successfully!")

        except Exception as e:
            self.take_screenshot("officer_failure", driver=driver)
            self.fail(f"Officer approval failed: {e}")


if __name__ == "__main__":
    output_dir = os.path.join(os.getcwd(), "Reports")
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    unittest.main(
        testRunner=HtmlTestRunner.HTMLTestRunner(
            output=output_dir,
            report_title="SBOSS End-to-End Test Report",
            combine_reports=True,
            add_timestamp=True
        ),
        verbosity=2
    )
