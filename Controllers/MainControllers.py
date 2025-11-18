from Pages.MainPages import MainPages


class MainControllers:
    def __init__(self, driver):
        self.driver=driver
        self.page=MainPages(self.driver)

    def adminClick(self):
        return self.page.adminElement().click()

    def jobClick(self):
        return self.page.jobElement().click()

    def jobTitlesClick(self):
        return self.page.jobTitlesElement().click()
