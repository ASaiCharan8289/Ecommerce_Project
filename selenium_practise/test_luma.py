from selenium import webdriver
import pytest
import time
from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import Select


class TestLuma:
"""
This is an testluma locators and testcases
"""
    @pytest.mark.reg
    def test_user_creation(self):
        driver = webdriver.Chrome()
        driver.get("https://magento.softwaretestingboard.com/")
        time.sleep(2)
        driver.maximize_window()
        time.sleep(10)

        driver.find_element(By.LINK_TEXT, "Create an Account").click()
        time.sleep(3)
        driver.find_element(By.ID, "firstname").send_keys("sai")
        time.sleep(2)
        driver.find_element(By.ID, "lastname").send_keys("charan")
        time.sleep(2)
        driver.find_element(By.CSS_SELECTOR, '[id="email_address"]').send_keys("sai123@gmail.com")
        time.sleep(2)
        driver.find_element(By.CSS_SELECTOR, '[id="password"]').send_keys("Charan@143")
        time.sleep(2)
        driver.find_element(By.CSS_SELECTOR, '[id="password-confirmation"]').send_keys("Charan@143")
        time.sleep(2)

        driver.find_element(By.CSS_SELECTOR, '[title="Create an Account"]').click()
        time.sleep(2)

        #  assert "https://magento.softwaretestingboard.com/" in driver.current_url
        driver.get("https://magento.softwaretestingboard.com/")
        time.sleep(3)
        # driver.back()

    @pytest.mark.sign_ins
    def test_sign_in_user(self):
        driver = webdriver.Chrome()
        driver.get("https://magento.softwaretestingboard.com/")

        driver.find_element(By.LINK_TEXT, "Sign In").click()

        driver.find_element(By.CSS_SELECTOR, '[id="email"]').send_keys("sai@gmail.com")

        driver.find_element(By.CSS_SELECTOR, '[name="login[password]"]').send_keys("charan@143")

        driver.find_element(By.CSS_SELECTOR, '[name="send"]').click()
        time.sleep(4)

    @pytest.mark.dps
    def test_drop_ele(self):
        driver = webdriver.Chrome()
        driver.get("https://magento.softwaretestingboard.com/")
        driver.maximize_window()
        time.sleep(2)

        drop_ele = driver.find_element(By.CSS_SELECTOR, '[id="ui-id-5"]')     # Dropdown of Tops selected
        drop_ele.click()
        time.sleep(3)

        drop_ele1 = driver.find_element(By.LINK_TEXT, 'Hoodies & Sweatshirts')   # Click on Hoodies and Sweatshirts
        time.sleep(3)
        drop_ele1.click()
        time.sleep(3)

        driver.find_element(By.CSS_SELECTOR, '[alt="Ajax Full-Zip Sweatshirt "]').click()   # Selected hoodie
        time.sleep(3)

        dp_size = driver.find_element(By.CSS_SELECTOR, '[option-label="M"]')   # Size
        time.sleep(3)
        # dp_size1 = Select(dp_size)
        # time.sleep(2)
        dp_size.click()
        time.sleep(2)

        dp_colour = driver.find_element(By.CSS_SELECTOR, '[option-id="53"]')  # Colour
        time.sleep(3)
        # dp_colour1 = Select(dp_colour)
        # dp_colour1.select_by_index(2)
        dp_colour.click()
        time.sleep(5)

        # dp_quan = driver.find_element(By.CSS_SELECTOR, '[title="Qty"]')   # Quantity
        # time.sleep(3)
        # dp_quan.click()
        # time.sleep(2)

        driver.find_element(By.CSS_SELECTOR, '[title="Add to Cart"]').click()       # adding the products to cart
        time.sleep(3)

        driver.find_element(By.CSS_SELECTOR, '[class="action showcart"]').click()  # checking the cart items yes/no
        time.sleep(3)

        driver.find_element(By.CSS_SELECTOR, '[id="top-cart-btn-checkout"]').click()  # Proceeding items
        time.sleep(3)

    # @pytest.mark.add_cart
    # def test_cart_added(self):        After adding item to cart
    #     driver = webdriver.Chrome()
    #
    #     driver.get("https://magento.softwaretestingboard.com/")
    #     driver.maximize_window()
    #     driver.implicitly_wait(3)
    #     time.sleep(3)
    #     res = TestLuma().test_drop_ele()
    #
    #     driver.find_element(By.CSS_SELECTOR, '[class="action showcart"]').click()
    #     time.sleep(3)