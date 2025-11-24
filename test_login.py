from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

# Options Chrome
chrome_options = Options()
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_argument("--headless")  # Facultatif si tu ne veux pas ouvrir le navigateur

# Lancer Chrome
driver = webdriver.Chrome(options=chrome_options)

# URL de test (exemple site de démonstration login)
driver.get("https://the-internet.herokuapp.com/login")

# Remplir le formulaire de login
driver.find_element(By.ID, "username").send_keys("tomsmith")
driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")
driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

time.sleep(2)

# Vérification
success_message = driver.find_element(By.ID, "flash").text
if "You logged into a secure area!" in success_message:
    print("✅ Test Login réussi")
else:
    print("❌ Test Login échoué")

driver.quit()
