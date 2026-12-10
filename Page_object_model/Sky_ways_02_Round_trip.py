from modules import *



def p1_Book_Round_trip(driver,url,from_,to,ticket_month,ticket_date,first_name,last_name,email,phone,seat_number_,card_number,card_expiry,cvv):
    driver.get(url)
    wait = WebDriverWait(driver,20)  
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//span[text()='Round trip']")))   
    driver.find_element(By.XPATH,"//span[text()='Round trip']").click()
    driver.find_element(By.ID,"from-city").send_keys("b")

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
        
    
                     
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//button[@data-testid='depart-day']")))
    dates = driver.find_elements(By.XPATH,"//button[@data-testid='depart-day']")

    for date in dates:
         if date.find_element(By.XPATH,"span[3]").text == ticket_month:
              if date.find_element(By.XPATH,"span[2]").text == ticket_date:
                   date.click()



    dates_return = driver.find_elements(By.XPATH,"//button[@data-testid='return-day']")

    for date in dates_return:
         if date.find_element(By.XPATH,"span[3]").text == "Dec":
              if date.find_element(By.XPATH,"span[2]").text == "12":
                   date.click()

    driver.find_element(By.XPATH,"//button[@type='submit']").click()

    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//ul[@data-testid='flight-list']/li/div")))

    flight_list = driver.find_elements(By.XPATH,"//ul[@data-testid='flight-list']/li/div")

    for flight in flight_list:
          price = (flight.find_element(By.XPATH,"div[3]/p").text)
          new_price = price.replace("₹","")
          new_price = new_price.replace(",","")
          new_price = new_price.replace(".00","")


          if int(new_price)<=4000:
              flight.find_element(By.XPATH,"div[3]/button").click()

    driver.find_element(By.XPATH,"//button[@data-testid='fare-basic']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//p[text()='Return']")))
    driver.find_element(By.XPATH,"//li[@data-testid='flight-card']/div/div/button").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//button[@data-testid='fare-basic']")))
    driver.find_element(By.XPATH,"//button[@data-testid='fare-basic']").click()

    wait.until(expected_conditions.visibility_of_element_located((By.ID,"pax-0-title")))

    title = Select(driver.find_element(By.ID,"pax-0-title"))
    title.select_by_value("mr")

    driver.find_element(By.ID,"pax-0-first").send_keys(first_name)
    driver.find_element(By.ID,"pax-0-last").send_keys(last_name)
    driver.find_element(By.ID,"contact-email").send_keys(email)
    driver.find_element(By.ID,"contact-phone").send_keys(phone)
    driver.find_element(By.XPATH,"//button[@type='submit']").click()

    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//div[@class='mx-auto w-fit']/div/button")))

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

    ticket_ = driver.find_elements(By.XPATH,"//div[@data-testid='ticket-leg']")

    assert 2 == len(ticket_)
    time.sleep(20)







     

     
    




