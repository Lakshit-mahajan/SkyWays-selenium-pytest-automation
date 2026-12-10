from math import exp

from modules import *


def P2_one_way_flight_for_two(driver,url,from_,to,ticket_month,ticket_date,first_name,first_name_2,last_name,last_name2,email,phone,seat_1,seat_2,card_number,card_expiry,cvv):
    driver.get(url)
    driver.implicitly_wait(10)
    driver.find_element(By.ID,"from-city").send_keys("d")
    action= ActionChains(driver)
    wait = WebDriverWait(driver,4)
    
    from_cities = driver.find_elements(By.XPATH,"//ul[@data-testid='from-suggestions']/li/button/span/strong")
    
    for city in from_cities:
            if city.text == from_:
                city.click()
                break
    
    driver.find_element(By.ID,"to-city").send_keys("b")
    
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
                      break

    else:
          print("month or date is not available")

    driver.find_element(By.XPATH,"//button[@data-testid='passengers-toggle']").click()
    action.move_to_element(driver.find_element(By.XPATH,"//button[@data-testid='adults-inc']")).click().perform()
    driver.find_element(By.XPATH,"//button[@type='submit']").click()
    driver.find_element(By.ID,"stops-0").click()
    driver.find_element(By.XPATH,"//button[@data-testid='sort-cheapest']").click()
    driver.find_element(By.XPATH,"//button[@data-testid='select-flight']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//button[@data-testid='fare-flex']")))
    driver.find_element(By.XPATH,"//button[@data-testid='fare-flex']").click()

    title = Select(driver.find_element(By.ID,"pax-0-title"))
    title.select_by_value("mr")
    title2 = Select(driver.find_element(By.ID,"pax-1-title"))
    title2.select_by_value("mr")

    
    driver.find_element(By.ID,"pax-0-first").send_keys(first_name)
    driver.find_element(By.ID,"pax-0-last").send_keys(last_name)
    driver.find_element(By.ID,"pax-1-first").send_keys(first_name_2)
    driver.find_element(By.ID,"pax-1-last").send_keys(last_name2)
    


    driver.find_element(By.ID,"contact-email").send_keys(email)
    driver.find_element(By.ID,"contact-phone").send_keys(phone)
    driver.find_element(By.XPATH,"//button[@type='submit']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//button[@data-testid='seat-pax-0']")))
    action.move_to_element(driver.find_element(By.XPATH,"//button[@data-testid='seat-pax-0']")).click().perform()
    
    try:
        if driver.find_element(By.XPATH,f"//button[@data-testid='seat-{seat_1}']").is_enabled():
            driver.find_element(By.XPATH,f"//button[@data-testid='seat-{seat_1}']").click()
    except:
          driver.find_element(By.XPATH,"//button[@data-status='available']").click()
          
    action.move_to_element(driver.find_element(By.XPATH,"//button[@data-testid='seat-pax-1']")).click().perform()

    try:
        if driver.find_element(By.XPATH,f"//button[@data-testid='seat-{seat_2}']").is_enabled():
            driver.find_element(By.XPATH,f"//button[@data-testid='seat-{seat_2}']").click()
    except:
            driver.find_element(By.XPATH,"//button[@data-status='available']").click()
    
    driver.find_element(By.XPATH,"//button[text()='Continue to payment']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.ID,"card-number")))

    driver.find_element(By.ID,"card-number").send_keys(card_number)
    driver.find_element(By.ID,"card-expiry").send_keys(card_expiry)
    driver.find_element(By.ID,"card-cvv").send_keys(cvv)

    driver.find_element(By.XPATH,"//button[@data-testid='pay-flight']").click()
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//p[@data-testid='booking-pnr']")))

    total = driver.find_elements(By.XPATH,"//ul[@data-testid='ticket-passengers']/li")
    assert 2 == len(total)
    time.sleep(10)
