import logging

class logGen():
    @staticmethod
    def logger():
        logger = logging.getLogger("OrangeHRM")
        if not logger.handlers:
            handler = logging.FileHandler("..\\Logs\\automation.log")
            handler.setFormatter(logging.Formatter("%(asctime)s: %(levelname)s: %(message)s", datefmt="%m/%d/%Y %I:%M:%S %p"))
            logger.addHandler(handler)
        logger.setLevel(logging.INFO)
        return logger
