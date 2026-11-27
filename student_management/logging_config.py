import logging,os


def setup_logging():

    os.makedirs("logs", exist_ok=True)



    app_logger = logging.getLogger("student_management")
    app_logger.setLevel(logging.DEBUG)
    app_logger.propagate = False

    if app_logger.handlers:
        return


    file_handler = logging.FileHandler(
        "logs/application.log",
        encoding="utf-8"
        )
    file_handler.setLevel(logging.DEBUG)
    error_handler = logging.FileHandler(
           "logs/error.log",
           encoding="utf-8"
    )

    error_handler.setLevel(logging.ERROR)

    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.WARNING)

    file_formatter = logging.Formatter(
        "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        datefmt="%d-%m-%Y %H:%M:%S"
    )

    console_formatter = logging.Formatter(
        "%(levelname)s - %(message)s"
    )

    file_handler.setFormatter(file_formatter)
    error_handler.setFormatter(file_formatter)
    console_handler.setFormatter(console_formatter)


    app_logger.addHandler(file_handler)
    app_logger.addHandler(error_handler)
    app_logger.addHandler(console_handler)


    
