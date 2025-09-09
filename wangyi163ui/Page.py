import time

from wangyi163ui.Base import Base
from selenium.webdriver.common.by import By
class Page(Base):
    ifrom_id=By.XPATH,'/html/body/div[3]/div[3]/div[1]/div/div[3]/div[1]/div[2]/iframe'
    def ifrom(self):
        self.infrome(self.ifrom_id)
    email_name=By.NAME,'email'
    def username(self):
        self.send_keys(self.email_name,"17634416495")
    password_loc=By.NAME,'password'
    def password(self):
        self.send_keys(self.password_loc,"123456Aa")
    login_loc=By.ID,'dologin'
    def login_click(self):
        self.click(self.login_loc)
    def luoji_lo(self):
        self.open_url("https://mail.163.com/")
        time.sleep(2)
        self.ifrom()
        time.sleep(2)
        self.username()
        time.sleep(2)
        self.password()
        time.sleep(2)
        self.login_click()
        time.sleep(5)



