import time
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from config.get_config import Config
from functions.email_verifier import EmailVerifier


class ShopeeAuthenticator:

    def __init__(self, driver: WebDriver, config: Config):
        self.driver = driver
        self.config = config

    def login(self):
        print("[SELENIUM] Bắt đầu quá trình đăng nhập Shopee...")
        self.driver.get(self.config.login_url)

        user_input = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input[name='loginKey']")))
        user_input.send_keys(self.config.shopee_username)

        pass_input = WebDriverWait(self.driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "input[name='password']")))
        pass_input.send_keys(self.config.shopee_password)

        time.sleep(0.5)
        login_button = WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[text()='Đăng nhập']")))
        login_button.click()
        print("[SELENIUM] Đã gửi thông tin đăng nhập.")

        try:
            WebDriverWait(self.driver, 5).until(EC.title_contains("Xác minh"))
            print("[SELENIUM] Shopee yêu cầu xác thực. Bắt đầu xử lý email...")
            return self._handle_email_verification()
        except TimeoutException:
            print("[SELENIUM] Không cần xác thực, đăng nhập thành công trực tiếp!")
            return True

    def _handle_email_verification(self):
        time.sleep(5)  # Chờ email được gửi đến
        email_verifier = EmailVerifier(self.config)
        verification_link = email_verifier.get_shopee_verification_link()

        if verification_link:
            print(f"[SELENIUM] Đang truy cập link xác thực...")
            self.driver.get(verification_link)
            time.sleep(5)
            return True
        else:
            print("[SELENIUM] Lỗi: Không thể lấy link xác thực từ email.")
            return False
