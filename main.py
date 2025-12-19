from src.commons.logger import LogManager
from src.pipeline.pipeline import process_files

def main():
    log_manager = LogManager()
    logger = log_manager.create_logger("pipeline_transaction")

    process_files(logger)

main()