from modules import *




def P1_Free_text_city(driver,url,from_,to,ticket_month,ticket_date):
    driver.get(url)
    wait = WebDriverWait(driver,5)
    wait.until(expected_conditions.visibility_of_element_located((By.ID,"from-city")))
    driver.find_element(By.ID,"from-city").clear()
    driver.find_element(By.ID,"from-city").send_keys(from_)

    driver.find_element(By.XPATH,"//input[@id='to-city']").send_keys("s")
    
    to_cities = driver.find_elements(By.XPATH,"//ul[@data-testid='to-suggestions']/li/button/span/strong")
    for city in to_cities:
        if city.text == to:
                city.click()
                break

    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//div[@role='radiogroup']/button")))
    dates = driver.find_elements(By.XPATH,"//div[@role='radiogroup']/button")
    
    for date in dates:
        if date.find_element(By.XPATH,"span[3]").text == ticket_month:
            if date.find_element(By.XPATH,"span[2]").text == ticket_date:
                date.click()

    driver.find_element(By.XPATH,"//button[@type='submit']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//div[@role='alert']/ul/li")))

    error_text = driver.find_element(By.XPATH,"//div[@role='alert']/ul/li").text
    
    expected_error_text = "Choose a departure city from the list"
    assert error_text == expected_error_text
         


