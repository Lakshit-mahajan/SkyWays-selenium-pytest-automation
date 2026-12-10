from modules import *



def P2_max_9_travellers(driver,url):

    driver.get(url)
    driver.implicitly_wait(4)
    driver.find_element(By.XPATH,"//button[@data-testid='passengers-toggle']").click()

    adult_increase_button = driver.find_element(By.XPATH,"//button[@data-testid='adults-inc']")
    children_increase_button = driver.find_element(By.XPATH,"//button[@data-testid='children-inc']")
    infants_increase_button = driver.find_element(By.XPATH,"//button[@data-testid='infants-inc']")
    total_adults = 1

    for i in range(12):
        adult_increase_button.click()
        total_adults = total_adults +1
        if driver.find_element(By.XPATH,"//span[@data-testid='adults-value']").text == "9":
            break


    if total_adults == 9:
        assert not children_increase_button.is_enabled()
        assert not infants_increase_button.is_enabled()
        assert not adult_increase_button.is_enabled()

    
    
    
