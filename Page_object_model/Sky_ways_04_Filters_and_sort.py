from modules import *



def P2_Filters_and_sort(driver,url,from_,to,ticket_month,ticket_date,Airline_name):
    driver.implicitly_wait(5)
    driver.get(url)
    driver.find_element(By.ID,"from-city").send_keys("m")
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
    wait.until(expected_conditions.visibility_of_element_located((By.ID,"stops-0")))
    driver.find_element(By.ID,"stops-0").click()

    Airlines = driver.find_elements(By.XPATH,"//div[@class='space-y-2'][2]/label")

    for airline in Airlines:
         if airline.find_element(By.XPATH,"span").text == Airline_name:
              airline.find_element(By.XPATH,"input").click()

    driver.find_element(By.ID,"dep-morning").click()
    driver.find_element(By.XPATH,"//button[text()='fastest']").click()

    flights_fastest = driver.find_elements(By.XPATH,"//ul[@class='space-y-3']/li/div/div[3]/p")

    prices = []

    for flights in flights_fastest:
        text_price = (flights.text)
        new_price = text_price.replace("₹","")
        new_price = new_price.replace(",","")
        new_price = new_price.replace(".00","")
        prices.append(int(new_price))
        
    sorted_list = sorted(prices)
    assert prices == sorted_list




