from dotenv import load_dotenv
import os

class Config:
    def __init__(self):
        load_dotenv()
        self.shopee_username = os.getenv("SHOPEE_USERNAME")
        self.shopee_password = os.getenv("SHOPEE_PASSWORD")
        self.gmail_app_password = os.getenv("GMAIL_APP_PASSWORD")
        self.driver_path = os.getenv("DRIVER_PATH",
                                     "/home/lehoang/PycharmProjects/PioneerX-Shopee-Crawl-Data/chromedriver-linux64/chromedriver")
        self.login_url = "https://shopee.vn/buyer/login"

        # Kiểm tra để đảm bảo các biến quan trọng đã được thiết lập
        if not all([self.shopee_username, self.shopee_password, self.gmail_app_password]):
            raise ValueError(
                "Lỗi: Vui lòng kiểm tra lại các biến SHOPEE_USERNAME, SHOPEE_PASSWORD, GMAIL_APP_PASSWORD trong file .env")
