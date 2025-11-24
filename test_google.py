from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

chrome_options = Options()
# chrome_options.add_argument("--headless")  # Décommenter pour exécution en arrière-plan
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://www.google.com")

time.sleep(2)

search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Selenium DevOps Tutorial")
search_box.submit()

time.sleep(3)

assert "Selenium" in driver.title
print("✅ Test réussi : Selenium est présent dans le titre")

driver.quit()

