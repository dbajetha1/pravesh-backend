import logging
import sys

class LoggerClient:
    def __init__(self, name: str = __name__, level: int = logging.INFO):
        """
        Initialize a logger instance.
        :param name: Logger name (typically __name__ of the module)
        :param level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        """
        self.logger = logging.getLogger(name)
        self.logger.setLevel(level)

        # Prevent adding multiple handlers if logger already has them
        if not self.logger.handlers:
            # Console handler
            console_handler = logging.StreamHandler(sys.stdout)
            console_handler.setLevel(level)

            # Formatter
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            console_handler.setFormatter(formatter)

            # Add handler
            self.logger.addHandler(console_handler)

    def get_logger(self):
        return self.logger