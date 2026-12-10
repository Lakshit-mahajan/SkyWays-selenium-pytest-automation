from modules import *




def P1_Same_origin_and_destination(driver,url,from_,to,ticket_month,ticket_date):
    driver.get(url)
    wait = WebDriverWait(driver,5)
    wait.until(expected_conditions.visibility_of_element_located((By.ID,"from-city")))
    driver.find_element(By.ID,"from-city").clear()
    driver.find_element(By.ID,"from-city").send_keys("s")

    from_cities = driver.find_elements(By.XPATH,"//ul[@data-testid='from-suggestions']/li")

    for city in from_cities:
        city_name = city.find_element(By.XPATH,"button/span/strong").text
        if city_name == from_:
            city.click()

    driver.find_element(By.ID,"to-city").send_keys("s")
    
    to_cities = driver.find_elements(By.XPATH,"//ul[@data-testid='to-suggestions']/li")
    for city in to_cities:
             city_name = city.find_element(By.XPATH,"button/span/strong").text
             if city_name == from_:
                 city.click()

    dates = driver.find_elements(By.XPATH,"//div[@role='radiogroup']/button")
        
    for date in dates:
        if date.find_element(By.XPATH,"span[3]").text == ticket_month:
            if date.find_element(By.XPATH,"span[2]").text == ticket_date:
                date.click()

    driver.find_element(By.XPATH,"//button[@type='submit']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//div[@role='alert']/ul/li")))
    expected_text = "Departure and destination must differ"

    error_text = driver.find_element(By.XPATH,"//div[@role='alert']/ul/li").text

    assert expected_text == error_text
    

