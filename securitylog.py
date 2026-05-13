import logging

logger = logging.getLogger("ATMLogger")
logger.setLevel(logging.DEBUG)

formatter = logging.Formatter('%(asctime)s - [User ID: %(user_id)s] - %(levelname)s - %(message)s', datefmt='%Y-%m-%d %H:%M:%S')

# First handler for logging info only
info_handler = logging.FileHandler("logs/system_info.log")
info_handler.setLevel(logging.INFO) # Info, warning, errors
info_handler.setFormatter(formatter)

# Second handler for critical security
error_handler = logging.FileHandler("logs/security_errors.log")
error_handler.setLevel(logging.ERROR) # Only errors
error_handler.setFormatter(formatter)

logger.addHandler(info_handler)
logger.addHandler(error_handler)

# Testing
active_user = "Srizal11"

# This should go to system_info.log ONLY
logger.info("User successfully withdrew $50.", extra={'user_id': active_user})

# This should go to BOTH system_info.log AND security_errors.log
logger.error("Multiple invalid PINs. Card swallowed.", extra={'user_id': active_user})