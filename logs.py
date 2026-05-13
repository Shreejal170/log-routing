import logging

log_format = '%(asctime)s - [User ID: %(user_id)s] - %(levelname)s - %(message)s'

logging.basicConfig(
    filename='atm_system.log',
    level=logging.DEBUG,
    format=log_format,
    datefmt='%Y-%m-%d %H:%M:%S'
)

active_user = 'SHREEJAL_001'

# logging.info("User successfully entered PIN.", extra={'user_id': active_user})
# logging.debug("Queried database for current balance.", extra={'user_id': active_user})


failed_attempts = 2
max_attempts = 3

if failed_attempts < max_attempts:
    logging.warning(f"Invalid PIN entered. Attempt {failed_attempts} of {max_attempts}.", extra={'user_id': active_user})
else:
    logging.error("Maximum PIN attempts reached. Account locked for security review.", extra={'user_id': active_user})