from re import X

from modules import *



def P2_infants_limit(driver,url,from_,to,ticket_month,ticket_date):
    driver.get(url)
    driver.implicitly_wait(10)
    driver.find_element(By.ID,"from-city").send_keys(from_[0])

    wait = WebDriverWait(driver,4)
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//ul[@data-testid='from-suggestions']/li/button/span/strong")))
    from_cities = driver.find_elements(By.XPATH,"//ul[@data-testid='from-suggestions']/li/button/span/strong")

    for city in from_cities:
        if city.text == from_:
            city.click()
            break

    driver.find_element(By.ID,"to-city").send_keys(to[0])

    to_cities = driver.find_elements(By.XPATH,"//ul[@data-testid='to-suggestions']/li/button/span/strong")
    for city in to_cities:
        if city.text == to:
            city.click()

    ticket_dates_month = driver.find_elements(By.XPATH,"//div[@role='radiogroup']/button")

    for ticket in ticket_dates_month:
        if ticket.find_element(By.XPATH,"span[3]").text == ticket_month:
            if ticket.find_element(By.XPATH,"span[2]").text == ticket_date:
                ticket.click()
                break
            
    
    else: print("month or date is not available")


    passenger_toggles = driver.find_element(By.XPATH,"//button[@data-testid='passengers-toggle']")

    action = webdriver.ActionChains(driver)
    action.move_to_element(passenger_toggles).click().perform()
    action.scroll_by_amount(0,400).perform()

    infants_increase_button =  driver.find_element(By.XPATH,"//button[@aria-label='Increase Infants (<2)']")

    driver.find_element(By.XPATH,"//button[@aria-label='Increase Adults (12+)']").click()
    driver.find_element(By.XPATH,"//button[@aria-label='Increase Infants (<2)']").click()
    infants_increase_button.click()

    (length_adults) = driver.find_element(By.XPATH,"//span[@data-testid='adults-value']").text
    (length_infants) = driver.find_element(By.XPATH,"//span[@data-testid='infants-value']").text
    if length_adults and length_infants == "2":
        assert not infants_increase_button.is_enabled()

