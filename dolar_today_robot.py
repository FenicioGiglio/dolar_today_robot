import undetected_chromedriver as uc # Pacote para evitar detecção do Selenium
from selenium.webdriver.common.by import By # Importa o By para localizar elementos
from selenium.webdriver.common.keys import Keys # Importa Keys para simular pressionamento de teclas
import time # Importa time para adicionar delays

# Configura as opções do Google Chrome
user_data_path = r"C:\Users\fenic\AppData\Local\Google\Chrome\User Data\Default" # Caminho para o perfil do usuário
profile_name = "Default" # Nome do perfil do Chrome

options = uc.ChromeOptions() # Cria uma instância de opções do Chrome
options.add_argument(f"--user-data-dir={user_data_path}")
options.add_argument(f"--profile-directory={profile_name}")

# Configurar o driver do Google Chrome
driver = uc.Chrome(options=options, use_subprocess=True)

# Abrir o site do Google
driver.get("https://google.com")
time.sleep(3)

# Encontrar a barra de pesquisa
search_box = driver.find_element(By.ID, "APjFqb")

# Digitar na barra de pesquisa simulando a digitação humana
search_text = "cotação do dólar hoje"
for letra in search_text:
    search_box.send_keys(letra)
    time.sleep(0.2)

time.sleep(1)

# Simulando o pressionamento da tecla Enter
search_box.send_keys(Keys.RETURN)

# Obtenha a cotação do dólar
dolar_value = driver.find_element(By.CSS_SELECTOR, ".DFlfde.SwHCTb")
print("Cotação do dólar hoje:", dolar_value.text)

# Fechar o navegador
driver.quit()