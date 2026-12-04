import logging
from typing import Any

logger = logging.getLogger(__name__)
logger.addHandler(logging.NullHandler())

class ScimaticError(Exception):
    pass

def _log_stderr(err: str, reason: str, tip: str, link: str) -> None:
    logger.error(err)
    logger.info(reason)
    logger.info(tip)
    logger.info(link)

    raise ScimaticError(err)

def _log_stdout(info: Any) -> None:
    logger.info(info)