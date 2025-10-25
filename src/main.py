import os
from src.config.settings import *
from src.logger.logger import Logger
from src.db.database import Database
from src.db.ingest import import_planilha
from src.rpa.automation import iniciar_driver, login, baixar_planilha, preencher_formulario

logger = Logger(LOG_DB_PATH)
db = Database(DB_PATH)
driver = iniciar_driver(DOWNLOAD_DIR)

try:
    login(driver, SITE_URL, USERNAME, PASSWORD)
    logger.info("Login realizado com sucesso.")

    caminho_planilha = baixar_planilha(driver, DOWNLOAD_DIR)
    if caminho_planilha:
        inseridos, ignorados = import_planilha(db, caminho_planilha)
        logger.info(f"{inseridos} inseridos, {ignorados} ignorados.")
    else:
        logger.error("Falha ao baixar a planilha.")

    pendentes = db.fetch_pendentes()
    preencher_formulario(driver, pendentes, db, logger)

except Exception as e:
    logger.error(str(e))
finally:
    driver.quit()
