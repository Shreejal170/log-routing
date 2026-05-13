import logging

class InfoOnlyFilter(logging.Filter):
    def filter(self, record):
        # record.levelno is the numeric value of the log (INFO = 20, ERROR = 40)
        # This returns True ONLY if the log is exactly INFO
        return record.levelno == logging.INFO
    
logger = logging.getLogger("FilterLogs")
logger.setLevel(logging.DEBUG)
formatter = logging.Formatter('%(asctime)s - [User ID: %(user_id)s] - %(levelname)s - %(message)s', datefmt='%Y-%m-%d %H:%M:%S')

# file
info_handler = logging.FileHandler("filtered_logs/info_only.log")
info_handler.setLevel(logging.INFO)
info_handler.setFormatter(formatter)
info_handler.addFilter(InfoOnlyFilter())

logger.addHandler(info_handler)

active_user = "Srizal77"

logger.info("User successfully withdrew $50.", extra={'user_id': active_user})
logger.error("User card blocked.", extra={'user_id': active_user})