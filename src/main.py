from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from config.get_config import Config
from functions.shopee_authenticator import ShopeeAuthenticator


def main():

    try:
        config = Config()
    except ValueError as e:
        print(e)
        return

    # 2. Khởi tạo trình duyệt
    service = Service(executable_path=config.driver_path)
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()

    try:
        # 3. Thực hiện đăng nhập
        authenticator = ShopeeAuthenticator(driver, config)
        login_successful = authenticator.login()

        if login_successful:
            print("\n[MAIN] Đăng nhập thành công! Sẵn sàng cho bước tiếp theo.")
            # === NƠI ĐỂ GỌI CÁC LỚP CÀO DỮ LIỆU SAU NÀY ===
            # ví dụ: scraper = ShopeeScraper(driver)
            #        scraper.scrape_products("băng đầu gối")
        else:
            print("\n[MAIN] Đăng nhập thất bại.")

    except Exception as e:
        print(f"\n[MAIN] Một lỗi không mong muốn đã xảy ra: {e}")
        driver.save_screenshot("main_error.png")
    finally:
        # 4. Đóng trình duyệt
        print("\n[MAIN] Đóng trình duyệt sau 10 giây...")
        # time.sleep(10) # Bỏ comment nếu muốn xem kết quả
        driver.quit()


if __name__ == "__main__":
    main()
