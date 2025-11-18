import time
import pytest
from Controllers.MainControllers import MainControllers
from pytest_bdd import scenarios, given, when, then


scenarios("Features/testCheckout.feature")




@given('the user is on the landing page of the website')
def user_is_on_the_landingpage(driver):
    driver.implicitly_wait(30)
    print('The user is on the landing page of the website')

@when('the user clicks on the Admin tab')
def user_clicks_admintab(driver):
    obj=MainControllers(driver)
    obj.adminClick()
    time.sleep(1)
   

@when('when the user clicks on the job tab and jobTitles tab')
def user_clicks_jobtab_and_jobTitesTab(driver):
    obj=MainControllers(driver)
    obj.jobClick()
    time.sleep(1)
    obj.jobTitlesClick()
     
@then('the entire job titles are displayed to the user')
def entire_jobtitles_are_displayed(driver):
    time.sleep(2)
    driver.save_screenshot("screenshots/jobTitles.png")
    time.sleep(1)



