import src.commons.fonctions_usuelles as fu 
from datetime import datetime
import os
import pandas as pd 
import src.pipeline.commons.processing as p
from sqlalchemy import create_engine

def process_files(logger,repository: str = "incoming_data"):
    files = fu.get_file_in_repository(repository)
    logger.info(f"{len(files)} fichier(s) trouvé(s) dans le répertoire")

    global_start = datetime.now()

    for file in files:
        logger.info(f"Traitement du fichier {file}")

        file_start = datetime.now()

        transaction_date = datetime.strptime(os.path.basename(file).split("_", 1)[1].replace(".csv", ""), "%d_%m_%Y").strftime("%Y-%m-%d")

        data = pd.read_csv(file, sep = ",")

        data["transaction_date"] = transaction_date

        rename_columns = {
            "description" : "name"
        }

        data.rename(columns = rename_columns, inplace = True)

        data, data_ko_tax = p.check_tax_value(data)

        if not data_ko_tax.empty:
            logger.warning("Attention, nous avons une erreur de calcul sur la TVA")

        engine = create_engine("sqlite:///retail.db")

        r = """
        SELECT
            DISTINCT id
        FROM
            transactions
        """

        with engine.connect() as active_engine:
            d = pd.read_sql(r, active_engine)

        unique_id = list(d["id"])

        data = data[~data["id"].isin(unique_id)]

        with engine.connect() as active_engine:
            try:
                data.to_sql("transactions", active_engine, if_exists = "append", index = False)
                logger.info("Insertion des données réussie")
            except Exception as e:
                logger.error(f"Erreur lors de l'insertion des données : {e}")

        logger.debug(f"Durée d'exécution du pipeline pour le fichier {file} : {datetime.now() - file_start}")

    logger.debug(f"Durée d'exécution de tout le pipeline : {datetime.now() - global_start}")

    logger.info("Traitement terminé pour tous les fichiers")