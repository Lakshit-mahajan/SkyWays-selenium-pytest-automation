from modules import *



def P1_book_a_one_way_flight(driver,url,from_,to,ticket_month,ticket_date,first_name,last_name,email,phone,seat_number_,card_number,card_expiry,cvv):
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

    flight_list = driver.find_elements(By.XPATH,"//ul[@data-testid='flight-list']/li/div")

    for flight in flight_list:
          price = (flight.find_element(By.XPATH,"div[3]/p").text)
          new_price = price.replace("₹","")
          new_price = new_price.replace(",","")
          new_price = new_price.replace(".00","")

          if int(new_price)<=3200:
              flight.find_element(By.XPATH,"div[3]/button").click()

   
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//button[@data-testid='fare-basic']")))
    driver.find_element(By.XPATH,"//button[@data-testid='fare-basic']").click()

    title = Select(driver.find_element(By.ID,"pax-0-title"))
    title.select_by_value("mr")

    driver.find_element(By.ID,"pax-0-first").send_keys(first_name)
    driver.find_element(By.ID,"pax-0-last").send_keys(last_name)
    driver.find_element(By.ID,"contact-email").send_keys(email)
    driver.find_element(By.ID,"contact-phone").send_keys(phone)
    driver.find_element(By.XPATH,"//button[@type='submit']").click()

    seats = driver.find_elements(By.XPATH,"//div[@class='mx-auto w-fit']/div/button")

    
    for seat in seats:
         seat_number= (seat.get_attribute("data-testid"))
         if seat_number == seat_number_:
              if seat.is_enabled():
                   seat.click()

    driver.find_element(By.XPATH,"//button[text()='Continue to payment']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.ID,"card-number")))

    driver.find_element(By.ID,"card-number").send_keys(card_number)
    driver.find_element(By.ID,"card-expiry").send_keys(card_expiry)
    driver.find_element(By.ID,"card-cvv").send_keys(cvv)

    driver.find_element(By.XPATH,"//button[@data-testid='pay-flight']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//p[@data-testid='booking-pnr']")))

    PNR = driver.find_element(By.XPATH,"//p[@data-testid='booking-pnr']").text







     

     
    





