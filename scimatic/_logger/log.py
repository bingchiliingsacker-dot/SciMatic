import logging
from typing import Any

"""
Logging system:

This is what powers SciMatic's friendly error system. It uses yet another standard library called logging.
"""

logger = logging.getLogger(__name__)

handler = logging.StreamHandler()
handler.setFormatter(logging.Formatter(
    '[%(asctime)s] | [%(levelname)s] | [%(name)s] %(message)s',
    datefmt='%m-%d-%Y %H:%M:%S'
))

logger.addHandler(handler)

class ScimaticError(Exception):
    pass

def _stderr(
    err: str,
    reason: str,
    tip: str,
    link: str,
    is_keter: bool = False
) -> None:
    logger.error(err)
    logger.info(reason)
    logger.info(tip)
    logger.info(link)

    if is_keter:
        logger.warning(
            '⚠️ Warning: This error is keter! This usually means the error produced a'
            'Data corruption failure, destructive side effect, or severe failure. '
            'To fix the issue, please follow the tips from the link/tip provided.'
        )

    raise ScimaticError(err)

def _stdout(
    info: Any
) -> None:
    logger.info(info)