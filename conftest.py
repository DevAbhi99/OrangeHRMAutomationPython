from selenium import webdriver
from selenium.webdriver.firefox.options import Options
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager
import time
import pytest
from dotenv import load_dotenv
import os
from Controllers.LoginControllers import LoginControllers
from Controllers.LogoutControllers import LogoutControllers

load_dotenv()

base_url=os.getenv('URL')
username=os.getenv('USER')
password=os.getenv('PASSWORD')



@pytest.fixture()
def driver():
    opts=Options()
    opts.add_argument("--headless")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--disable-gpu")
    opts.set_preference("accept_insecure_certs", True)
    service=Service(GeckoDriverManager().install())
    driver=webdriver.Firefox(service=service, options=opts)
    obj1=LoginControllers(driver)
    obj2=LogoutControllers(driver)
    driver.get(f'{base_url}')
    driver.maximize_window()
    driver.implicitly_wait(30)
    obj1.usernameFill(f'{username}')
    time.sleep(1)
    obj1.passwordFill(f'{password}')
    time.sleep(1)
    obj1.loginBtnClick()
    time.sleep(1)
    yield driver
    obj2.profileClick()
    time.sleep(1)
    obj2.logoutBtnClick()
    time.sleep(1)
    driver.quit()




