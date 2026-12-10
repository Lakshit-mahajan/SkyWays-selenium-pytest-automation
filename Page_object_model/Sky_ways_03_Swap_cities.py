from modules import *


def P2_swap_cities(driver,url,from_,to):

    driver.get(url)
    wait = WebDriverWait(driver,4)
    wait.until(expected_conditions.visibility_of_element_located((By.ID,"from-city")));
    driver.find_element(By.ID,"from-city").send_keys("b")

    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//ul[@data-testid='from-suggestions']/li/button/span/strong")))
    from_cities = driver.find_elements(By.XPATH,"//ul[@data-testid='from-suggestions']/li/button/span/strong")

    for city in from_cities:
        if city.text == "Bengaluru":
            city.click()
            break

        


    driver.find_element(By.ID,"to-city").send_keys("s")
    wait.until(expected_conditions.visibility_of_element_located((By.XPATH,"//ul[@data-testid='to-suggestions']")));
    to_cities = driver.find_elements(By.XPATH,"//ul[@data-testid='to-suggestions']/li/button/span/strong")

    for cities in to_cities:
        if cities.text == to:
            cities.click()
            break

    driver.find_element(By.XPATH,"//button[@data-testid='swap-cities']").click()
    from_city = driver.find_element(By.ID,"from-city").get_attribute("value")
    to_city =  driver.find_element(By.ID,"to-city").get_attribute("value")

    assert (to) in (from_city)
    assert (from_) in (to_city)

