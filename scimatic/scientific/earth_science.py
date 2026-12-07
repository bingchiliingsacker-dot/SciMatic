from ..utils.conversion.temperature import convert_temp
from math import log
from .._logger import log as logger


def wind_chill(
    t: float,
    v: float,
    temp: str = 'f',
    stdout: bool = False,
    stderr: bool = False
) -> float:
    formula = 35.74 + (0.6215 * t) - (35.75 * v ** 0.16) + (0.4275 * t * v ** 0.16)

    if temp not in ['c', 'f', 'k', 'r', 're']:
        if stderr:
            logger._stderr(
                '💥 SciMatic failed [Scm-E0005].',
                '☝️ Reason: Temperature unit does not exist or is not supported.',
                '💡 Tip: The supported temperatures are as follow: Celsius(c), Fahrenheit(f), Kelvin(k), Rankine(r), '
                'Reamur(re)',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0005%5D.md'
            )
        raise ValueError('SI unit for temperature not found. If you cannot find what caused this, set stderr=True.')

    output = convert_temp(formula, 'f', temp, stderr=stderr)

    if stdout:
        logger._stdout(f'{output}{temp}')
    return output


def dew_point(
    t: float,
    rh: float,
    temp: str = 'c',
    stdout: bool = False,
    stderr: bool = False
) -> float:
    if rh <= 0:
        if stderr:
            logger._stderr(
                '💥 SciMatic failed [Scm-E0014].',
                '☝️ Reason: Relative Humidity(rh) is not a positive or real number (rh ∉ ℝ or rh < 0).',
                '💡 Tip: Change the rh value to a real number.',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0014%5D.md'
            )
        raise ValueError('Relative Humidity cannot be 0. Refer to the text above for more information.')

    y = log(rh / 100) + (17.62 * t) / (243.12 + t)

    td = (243.12 * y) / (17.62 - y)

    if temp not in ['c', 'f', 'k', 'r', 're']:
        if stderr:
            logger._stderr(
                '💥 SciMatic failed [Scm-E0005].',
                '☝️ Reason: Temperature unit does not exist or is not supported.',
                '💡 Tip: The supported temperatures are as follow: Celsius(c), Fahrenheit(f), Kelvin(k), Rankine(r), '
                'Reamur(re)',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0005%5D.md'
            )
        raise ValueError('SI unit for temperature not found. If you cannot find what caused this, set stderr=True.')

    output = convert_temp(td, 'c', temp, stderr=stderr)

    if stdout:
        logger._stdout(f'{output}{temp}')
    return output