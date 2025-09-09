from selenium.webdriver import ActionChains
from selenium.webdriver.support.wait import  WebDriverWait
class Base():
    def __init__(self,driver):
        self.driver=driver
    def open_url(self,url):
        self.driver.get(url)
    def find_element(self,loc):
        try:
            WebDriverWait(self.driver,20,0.5).until(lambda driver:driver.find_element(*loc))
            return self.driver.find_element(*loc)
        except Exception as e:
            print(e)
    def click(self,loc):
        self.find_element(loc).click()
    def send_keys(self,loc,info):
        self.find_element(loc).send_keys(info)
    def xuanting(self,loc):
        ActionChains(self.driver).move_to_element(self.find_element(loc)).perform()
    def tests(self,loc):
        return self.find_element(loc).text
    def infrome(self,info):
        self.driver.switch_to.frame(self.find_element(info))