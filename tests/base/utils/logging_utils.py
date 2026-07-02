import logging
import inspect


class Loggen:
    @staticmethod
    def loggen():
        for handler in logging.root.handlers[:]:
            logging.root.removeHandler(handler)

        method = inspect.stack()[1][3]

        logging.basicConfig(
            filename='automation.log',
            format='%(asctime)s: %(levelname)s: %(name)s: %(message)s:',
            datefmt='%Y-%m-%d %H:%M:%S',
        )
        logger = logging.getLogger(method)
        logger.setLevel(logging.DEBUG)
        return logger
