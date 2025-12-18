from logger_config import setup_logger

logger = setup_logger()

def demo_logging():
    logger.debug("DEBUG: отладочная информация")
    logger.info("INFO: обычное информационное сообщение")
    logger.warning("WARNING: потенциальная проблема")
    logger.error("ERROR: произошла ошибка")
    logger.critical("CRITICAL: критическая ошибка")

def demo_exception():
    try:
        result = 10 / 0
    except Exception:
        logger.exception("EXCEPTION: ошибка с трассировкой стека")

def demo_extra():
    logger.log(25, "LOG: кастомный уровень логгирования")

if __name__ == "__main__":
    logger.info("=== Запуск тестового проекта ===")
    demo_logging()
    demo_exception()
    demo_extra()
    logger.info("=== Завершение работы ===")
