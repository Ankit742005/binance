import logging
import sys

def setup_logger(log_file: str = "trading_bot.log") -> logging.Logger:
    """
    Configure and return a logger that writes to both a file and standard output.
    """
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.DEBUG)

    # Avoid adding handlers multiple times if setup_logger is called repeatedly
    if not logger.handlers:
        # Create formatter
        formatter = logging.Formatter(
            '%(asctime)s | %(levelname)s | %(name)s | %(message)s'
        )

        # File Handler - logs everything
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(logging.DEBUG)
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

        # Console Handler - only logs INFO and above, can be removed if strictly only file needed
        # We will keep it because Typer output might be separate, but it's good to have basic info
        # on console. Since Typer/Rich handles nice output, we might want to restrict console logging
        # to warnings/errors to avoid cluttering the UI.
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.WARNING)
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)

    return logger

logger = setup_logger()
