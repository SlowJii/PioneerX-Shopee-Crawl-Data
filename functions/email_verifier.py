import imaplib
import email
import re
from config.get_config import Config

class EmailVerifier:
    def __init__(self, config : Config):
        self.config = config
        self.IMAP_SERVER = "imap.gmail.com"

    def get_shopee_verification_link(self):
        try:
            print("\n[EMAIL] Đang kết nối tới server email...")
            mail = imaplib.IMAP4_SSL(self.IMAP_SERVER)
            mail.login(self.config.shopee_username, self.config.gmail_app_password)
            mail.select("inbox")
            print("[EMAIL] Đã kết nối thành công.")

            print("[EMAIL] Đang tìm email xác thực từ Shopee...")
            status, messages = mail.search(None,
                                           '(FROM "security@otp.shopee.vn" SUBJECT "Cảnh báo bảo mật Tài khoản Shopee")')

            if status != "OK" or not messages[0]:
                print("[EMAIL] Không tìm thấy email xác thực.")
                return None

            latest_email_id = messages[0].split()[-1]
            status, msg_data = mail.fetch(latest_email_id, "(RFC822)")

            link = None
            for response in msg_data:
                if isinstance(response, tuple):
                    msg = email.message_from_bytes(response[1])
                    if msg.is_multipart():
                        for part in msg.walk():
                            if "text/html" in part.get_content_type():
                                body = part.get_payload(decode=True).decode()
                                match = re.search(r'href="([^"]+vn.shp.ee[^"]+)"', body)
                                if match:
                                    link = match.group(1).replace("&amp;", "&")
                                    print("[EMAIL] Đã tìm thấy link xác thực!")
                                    break
                    if link:
                        break

            mail.close()
            mail.logout()
            return link
        except Exception as e:
            print(f"[EMAIL] Đã xảy ra lỗi khi đọc email: {e}")
            return None
