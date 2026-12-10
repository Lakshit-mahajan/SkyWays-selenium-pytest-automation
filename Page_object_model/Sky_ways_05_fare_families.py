from modules import *



def P2_Fare_families(driver,url,from_,to,ticket_month,ticket_date):
    driver.implicitly_wait(5)
    driver.get(url)
    driver.find_element(By.ID,"from-city").send_keys("b")
    wait = WebDriverWait(driver,5)
    
    from_cities = driver.find_elements(By.XPATH,"//ul[@data-testid='from-suggestions']/li/button/span/strong")

    for city in from_cities:
        if city.text == from_:
            city.click()
            break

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

    wait = WebDriverWait(driver,10)
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//ul[@data-testid='flight-list']/li/div")))

    driver.find_element(By.XPATH,"//ul[@data-testid='flight-list']/li/div/div/button").click()


    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//div[@data-testid='fare-options']")))

    total_ = driver.find_elements(By.XPATH,"//div[@data-testid='fare-options']")
    assert 1 == len(total_)
