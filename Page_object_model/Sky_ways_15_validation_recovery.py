from math import exp
from re import X

from modules import *



def p2_validation_recovery(driver,url,from_,to,ticket_month,ticket_date,wrong_first_name,first_name,last_name,email,phone):
    driver.get(url)
    driver.implicitly_wait(5)
    wait = WebDriverWait(driver,10)  
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//span[text()='Round trip']")))   
    driver.find_element(By.ID,"from-city").send_keys(from_)


    driver.find_element(By.ID,"to-city").send_keys("s")
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//ul[@data-testid='to-suggestions']/li/button/span/strong")))

    to_cities = driver.find_elements(By.XPATH,"//ul[@data-testid='to-suggestions']/li/button/span/strong")
    for city in to_cities:
        if city.text == to:
            city.click()

    dates = driver.find_elements(By.XPATH,"//button[@data-testid='depart-day']")
    
    for date in dates:
        if date.find_element(By.XPATH,"span[3]").text == ticket_month:
            if date.find_element(By.XPATH,"span[2]").text == ticket_date:
                date.click()

    driver.find_element(By.XPATH,"//button[@type='submit']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//li[text()='Choose a departure city from the list']")))

    from_cities = driver.find_elements(By.XPATH,"//ul[@data-testid='from-suggestions']/li/button/span/strong")
    for city in from_cities:
        if city.text == from_:
            city.click()

    driver.find_element(By.XPATH,"//button[@type='submit']").click()

    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//button[@data-testid='select-flight']")))
    driver.find_element(By.XPATH,"//button[@data-testid='select-flight']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//button[@data-testid='fare-flex']")))
    driver.find_element(By.XPATH,"//button[@data-testid='fare-flex']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.ID,"pax-0-title")))

    title = Select(driver.find_element(By.ID,"pax-0-title"))
    title.select_by_value("mr")

    driver.find_element(By.ID,"pax-0-first").send_keys(wrong_first_name)
    driver.find_element(By.ID,"pax-0-last").send_keys(last_name)
    driver.find_element(By.ID,"contact-email").send_keys(email)
    driver.find_element(By.ID,"contact-phone").send_keys(phone)
    driver.find_element(By.XPATH,"//button[@type='submit']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//p[text()='Letters only, 2+ characters']")))
    driver.find_element(By.ID,"pax-0-first").clear()
    driver.find_element(By.ID,"pax-0-first").send_keys(first_name)
    driver.find_element(By.XPATH,"//button[@type='submit']").click()


    status = driver.find_element(By.XPATH,"//h1[text()='Choose seats']").is_displayed()
    assert True == status

