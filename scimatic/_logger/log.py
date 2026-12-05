import logging
from typing import Any

"""
Logging system:

This is what powers SciMatic's friendly error system. It uses yet another standard library called logging.
"""

logger = logging.getLogger(__name__)
logger.addHandler(logging.NullHandler())

class ScimaticError(Exception):
    pass

def _stderr(
    err: str,
    reason: str,
    tip: str,
    link: str
) -> None:
    logger.error(err)
    logger.info(reason)
    logger.info(tip)
    logger.info(link)

    raise ScimaticError(err)

def _stdout(
    info: Any
) -> None:
    logger.info(info)