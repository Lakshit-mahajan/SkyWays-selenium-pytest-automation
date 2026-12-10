from ast import Try
from tempfile import TemporaryFile
from warnings import catch_warnings

from modules import *


def P2_return_before_departure(driver,url,from_,to,ticket_month,ticket_date,first_name,last_name,email,phone):
    driver.get(url)
    driver.implicitly_wait(10)
    driver.find_element(By.ID,"from-city").send_keys("b")

    from_cities = driver.find_elements(By.XPATH,"//ul[@data-testid='from-suggestions']/li/button/span/strong")

    for city in from_cities:
        if city.text == from_:
            city.click()
            break

    driver.find_element(By.ID,"to-city").send_keys("s")

    to_cities = driver.find_elements(By.XPATH,"//ul[@data-testid='to-suggestions']/li/button/span/strong")
    for city in to_cities:
        if city.text == to:
            city.click()
            break

    dates = driver.find_elements(By.XPATH,"//div[@role='radiogroup']/button")
      
    for date in dates:
        if date.find_element(By.XPATH,"span[3]").text == ticket_month:
            if date.find_element(By.XPATH,"span[2]").text == ticket_date:
                date.click()

    driver.find_element(By.XPATH,"//span[text()='Round trip']").click()

    d = int(ticket_date)
    m = int(12)

    if driver.find_element(By.XPATH,f"//div[@class='grid gap-6 md:grid-cols-2']/div[2]/div//button[@data-date='2026-{m}-{d-1}']").is_enabled():
                assert not (1==1,"return before departure data is enabled")

    time.sleep(10)
    


    




    