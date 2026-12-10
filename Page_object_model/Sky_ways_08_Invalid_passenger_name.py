from modules import *


def P2_Invalid_passenger_name(driver,url,from_,to,ticket_month,ticket_date,first_name,last_name,email,phone):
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

    driver.find_element(By.XPATH,"//button[@type='submit']").click()
    flight_list = driver.find_elements(By.XPATH,"//ul[@data-testid='flight-list']/li/div")

    for flight in flight_list:
          price = (flight.find_element(By.XPATH,"div[3]/p").text)
          new_price = price.replace("₹","")
          new_price = new_price.replace(",","")
          new_price = new_price.replace(".00","")

          if int(new_price)<=3200:
              flight.find_element(By.XPATH,"div[3]/button").click()

    wait = WebDriverWait(driver,10)
   
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//button[@data-testid='fare-basic']")))
    driver.find_element(By.XPATH,"//button[@data-testid='fare-basic']").click()

    title = Select(driver.find_element(By.ID,"pax-0-title"))
    title.select_by_value("mr")

    driver.find_element(By.ID,"pax-0-first").send_keys(first_name)
    driver.find_element(By.ID,"pax-0-last").send_keys(last_name)
    driver.find_element(By.ID,"contact-email").send_keys(email)
    driver.find_element(By.ID,"contact-phone").send_keys(phone)
    driver.find_element(By.XPATH,"//button[@type='submit']").click()

    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//section[@data-testid='pax-0']/div[2]/p")))

    expected_text = "Letters only, 2+ characters"
    actual_text = driver.find_element(By.XPATH,"//section[@data-testid='pax-0']/div[2]/p").text
    assert actual_text == expected_text

   


