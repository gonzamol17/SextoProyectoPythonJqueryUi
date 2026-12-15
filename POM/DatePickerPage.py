import time
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.select import Select


class DatePickerLocators:
    calendarField = (By.ID, "datepicker")
    calendarMonth = (By.CSS_SELECTOR, "#ui-datepicker-div span.ui-datepicker-month")
    calendarYear = (By.CSS_SELECTOR, "#ui-datepicker-div span.ui-datepicker-year")
    calendarMonthYear = (By.CSS_SELECTOR, "#ui-datepicker-div>div>div")
    nextMonthYear = (By.CSS_SELECTOR, "#ui-datepicker-div a.ui-datepicker-next.ui-corner-all")
    previousMonthYear = (By.CSS_SELECTOR, "#ui-datepicker-div a.ui-datepicker-prev.ui-corner-all")




class DatePickerPage:

    def __init__(self, driver):
        self.driver = driver


    def clickCalendarField(self):
        self.driver.find_element(*DatePickerLocators.calendarField).click()

    def getCalendarMonth(self):
        return self.driver.find_element(*DatePickerLocators.calendarMonth).text

    def getCalendarYear(self):
        return self.driver.find_element(*DatePickerLocators.calendarYear).text

    def getCalendarMonthYear(self):
        return self.driver.find_element(*DatePickerLocators.calendarMonthYear).text

    def nextMonthAndYear(self):
        self.driver.find_element(*DatePickerLocators.nextMonthYear).click()

    def selectDay(self, day):
        self.driver.find_element(By.XPATH, "//a[contains(text(),'" + str(day) + "')]").click()

    def selectYear(self, exy):
        acy = self.getCalendarYear()
        while acy != exy:
            if int(acy) < int(exy):
                self.driver.find_element(*DatePickerLocators.nextMonthYear).click()
            else:
                self.driver.find_element(*DatePickerLocators.previousMonthYear).click()
            time.sleep(1)
            acy = self.getCalendarYear()


    def getallDateSelected(self):
        return self.driver.find_element(*DatePickerLocators.calendarField).get_attribute('value')

    def chooseMonthDayAndYear(self, month, year, day):
        months = [
            "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December"
        ]

        acy = self.getCalendarYear()
        acm = self.getCalendarMonth()

        while acy != year or acm != month:

            if int(acy) < int(year):
                self.nextMonthAndYear()

            elif int(acy) > int(year):
                self.previousMonthAndYear()

            elif months.index(acm) < months.index(month):
                self.nextMonthAndYear()

            else:
                self.previousMonthAndYear()

            time.sleep(0.5)

            acy = self.getCalendarYear()
            acm = self.getCalendarMonth()

        self.selectDay(day)
        return 1

    def previousMonthAndYear(self):
        self.driver.find_element(*DatePickerLocators.previousMonthYear).click()