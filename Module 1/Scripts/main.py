import shutil
from pathlib import Path
import logging

#initialisation du logging
logging.basicConfig(filename=r"C:\Users\mameg\OneDrive\Documents\MODULES PYTHON\Module 1\Logs\run.log", level=logging.INFO)

logging.info("debut du script de copie des shapefiles")
# lister tous les shapefilesdans le repertoire source
folder =Path(r"C:\Users\mameg\OneDrive\Documents\MODULES PYTHON\Module 1\Donnees\Input")
for shp in folder.rglob("*.shp"):
    logging.info(f"affichage du shapefile dans la console: {shp.name}")
    print(shp.name)
    

    logging.info(f"copie du shapefile: {shp.name}")
# copier ver un dossier de destination
    destination =Path(r"C:\Users\mameg\OneDrive\Documents\MODULES PYTHON\Module 1\Donnees\Output")/shp.name
    shutil.copy(shp, destination)
logging.info("fin du script de copie des shapefiles")
