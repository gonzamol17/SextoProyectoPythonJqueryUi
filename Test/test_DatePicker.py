import time
import pytest
import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__),"..",".."))
from Utils.BaseClass import BaseClass
from POM.HomePage import HomePage
from POM.DatePickerPage import DatePickerPage


class TestDatePicker(BaseClass):

    def test_DatePicker(self):
        log = self.get_Logger()
        driver = self.driver
        hp = HomePage(driver)
        hp.clickDatePickerLink()
        time.sleep(2)
        driver.switch_to.frame(0)
        time.sleep(2)
        dp = DatePickerPage(driver)
        dp.clickCalendarField()
        time.sleep(2)
        print("\nCurrent Month "+dp.getCalendarMonth())
        print("Current Year "+dp.getCalendarYear())
        #Con el metodo de abajo obtengo mes y año
        #data = dp.getCalendarMonthYear()
        #Con esta sentencia de abajo, lo que hago es al texto de mes y año que vienen
        #juntos a través de un espacio le digo que imprima solo uno o el otro, es decir el año o el mes
        #dependiendo la posición del texto que necesito
        #print(data.split(" ")[1])
        time.sleep(2)
        #la de abajo con el while es una forma de buscar el año
        #while dp.getCalendarYear() != "2024":
        #    dp.nextMonthAndYear()
        #    time.sleep(1)
        #y este metodo de abajo es otra forma y que se haga en el propio método
        #dentro del object de DatePicker
        dp.selectYear("2025")
        months = [
            "January", "February", "March", "April", "May", "June",
            "July", "August", "September", "October", "November", "December"
        ]
        while dp.getCalendarMonth() != "June":
            current_month = dp.getCalendarMonth()
            if months.index(current_month) < months.index("June"):
                dp.nextMonthAndYear()
            else:
                dp.previousMonthAndYear()

            time.sleep(1)
        time.sleep(2)
        print("Month Selected " + dp.getCalendarMonth())
        print("Year Selected " + dp.getCalendarYear())
        dp.selectDay(22)
        time.sleep(2)
        print("Now the date selected and visualized in the text box is: "+dp.getallDateSelected())
        time.sleep(2)




