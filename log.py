from logging import getLogger, Formatter, StreamHandler, DEBUG, INFO, WARN, ERROR, CRITICAL

def get_logger(name):
    logger = getLogger(name)
    logger.setLevel(DEBUG)
    formatter = Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    console_handler = StreamHandler()
    console_handler.setLevel(DEBUG)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    return logger
