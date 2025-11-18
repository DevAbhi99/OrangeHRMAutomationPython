from Pages.LogoutPages import LogoutPages

class LogoutControllers:

    def __init__(self, driver):
        self.driver=driver
        self.page=LogoutPages(self.driver)

    def profileClick(self):
        return self.page.profileElement().click()

    def logoutBtnClick(self):
        return self.page.logoutBtnElement().click()