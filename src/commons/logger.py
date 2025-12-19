import re 
from datetime import datetime
import logging
import os 

class LogManager:
    """
    Gestionnaire de logs :
    - Création d'un fichier log par jour
    - Nettoyage des anciens logs (conserve max N fichiers)
    """

    def __init__(self, log_dir="logs", max_logs=7):
        self.log_dir = log_dir
        self.max_logs = max_logs
        os.makedirs(self.log_dir, exist_ok=True)

    def _get_log_date(self, filename):
        """Extrait la date d'un fichier de log en cherchant une date au format YYYY-MM-DD."""
        match = re.search(r"(\d{4}-\d{2}-\d{2})", filename)
        if match:
            try:
                return datetime.strptime(match.group(1), "%Y-%m-%d")
            except ValueError:
                return None
        return None

    def _clean_old_logs(self):
        """Supprime les fichiers de log les plus anciens si le nombre dépasse max_logs."""
        log_files = [f for f in os.listdir(self.log_dir) if f.endswith(".log")]
        log_dates = []

        for file in log_files:
            log_date = self._get_log_date(file)
            if log_date:
                log_dates.append((log_date, file))

        if len(log_dates) > self.max_logs:
            log_dates.sort()
            oldest_file = log_dates[0][1]
            os.remove(os.path.join(self.log_dir, oldest_file))
            logging.debug(f"Fichier supprimé : {oldest_file}")

    def create_logger(self, log_file_prefix="app"):
        """Crée et configure un logger avec un fichier basé sur la date du jour."""
        date_du_jour = datetime.today().strftime("%Y-%m-%d")
        log_filename = os.path.join(self.log_dir, f"{log_file_prefix}_{date_du_jour}.log")

        logging.basicConfig(
            filename=log_filename,
            level=logging.DEBUG,
            format="%(levelname)s - %(asctime)s - %(message)s",
            datefmt="%d-%b-%y %H:%M:%S",
            filemode="w"
        )

        self._clean_old_logs()
        return logging.getLogger(log_file_prefix)