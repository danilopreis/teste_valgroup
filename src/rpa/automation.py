import os, time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def iniciar_driver(download_dir):
    options = Options()
    options.add_experimental_option("prefs", {"download.default_directory": download_dir, "download.prompt_for_download": False})
    service = Service()
    return webdriver.Chrome(service=service, options=options)

def login(driver, url, username, password):
    driver.get(url)
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.ID, "username"))).send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.ID, "loginBtn").click()
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "alert-success")))

def baixar_planilha(driver, download_dir):
    driver.find_element(By.XPATH, "//a[contains(@href, '/download')]").click()
    inicio = time.time()
    while time.time() - inicio < 60:
        arquivos = [os.path.join(download_dir, f) for f in os.listdir(download_dir) if f.endswith(".xlsx")]
        if arquivos:
            return max(arquivos, key=os.path.getctime)
        time.sleep(2)
    return None

def preencher_formulario(driver, funcionarios, db, logger):
    for f in funcionarios:
        campos = driver.find_elements(By.CSS_SELECTOR, "input.form-control, textarea.form-control")
        valores = [f[1], f[2], f[3], f[4], f[5], f[6], f[7]]
        for campo, valor in zip(campos, valores):
            campo.clear()
            campo.send_keys(str(valor))
        driver.find_element(By.XPATH, "//button[contains(., 'Cadastrar Funcionário')]").click()
        db.mark_concluido(f[0])
        logger.info(f"Funcionário {f[1]} cadastrado com sucesso.")
        time.sleep(5)
