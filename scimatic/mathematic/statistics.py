import math

from .errors import ConstantError, DataError
from .._logger import log

type Number = int | float


def _interpolate(sorted_data: list[Number], position: float, stderr: bool = False) -> float:
    """
    Interpolate (or pick) the value at the given 1-based position in sorted_data.
    Position may be non-integer; we interpolate between floor(position) and ceil(position).
    If position <= 1 returns the first element; if position >= n returns the last element.
    """
    n = len(sorted_data)
    if n == 0:
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0008].',
                f'☝️ Reason: Given list is empty. {sorted_data}',
                '💡 Tip: Give an array with data in it. Eg. [1, 2, 3, 4]',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0008%5D.md'
            )
        raise DataError("Raw data is empty. If you cannot figure out what went wrong, set stderr=True.")

    # If position is at or below the first element, return first
    if position <= 1:
        return float(sorted_data[0])

    # If position is at or beyond the last element, return last
    if position >= n:
        return float(sorted_data[-1])

    if float(position).is_integer():
        return float(sorted_data[int(position) - 1])

    lower_idx = int(math.floor(position))      # 1-based index
    upper_idx = lower_idx + 1
    fraction = position - lower_idx

    lower_value = sorted_data[lower_idx - 1]
    upper_value = sorted_data[upper_idx - 1]
    return float(lower_value + fraction * (upper_value - lower_value))


def quartile(raw_data: list[Number], k: int, stdout: bool = False, stderr: bool = False) -> float:
    if isinstance(k, bool) or not isinstance(k, int) or not (1 <= k <= 3):
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0005].',
                f'☝️ Reason: Constant k holds an invalid value. {k}',
                '💡 Tip: Set its value to a valid value. 1, 2, 3',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0005%5D.md'
            )
        raise ConstantError('Invalid constant. If you cannot figure out what went wrong, set stderr=True.')

    if len(raw_data) == 0:
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0008].',
                f'☝️ Reason: Given list is empty. {raw_data}',
                '💡 Tip: Give an array with data in it. Eg. [1, 2, 3, 4]',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0008%5D.md'
            )
        raise DataError("Raw data is empty. If you cannot figure out what went wrong, set stderr=True.")

    processed_data = sorted(raw_data)
    n = len(processed_data)
    position = k * (n + 1) / 4
    if stdout:
        log._stdout(position)
        log._stdout(f'Q{k} = {k}({n} + 1) / 4')

    return _interpolate(processed_data, position, stderr=stderr)


def decile(raw_data: list[Number], k: int, stdout: bool = False, stderr: bool = False) -> float:
    if isinstance(k, bool) or not isinstance(k, int) or not (1 <= k <= 9):
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0005].',
                f'☝️ Reason: Constant k holds an invalid value. {k}',
                '💡 Tip: Set its value to a valid value. 1 \u2264 k \u2264 9',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0005%5D.md'
            )
        raise ConstantError('Invalid constant. If you cannot figure out what went wrong, set stderr=True.')

    if len(raw_data) == 0:
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0008].',
                f'☝️ Reason: Given list is empty. {raw_data}',
                '💡 Tip: Give an array with data in it. Eg. [1, 2, 3, 4]',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0008%5D.md'
            )
        raise DataError("Raw data is empty. If you cannot figure out what went wrong, set stderr=True.")

    processed_data = sorted(raw_data)
    n = len(processed_data)
    position = k * (n + 1) / 10
    if stdout:
        log._stdout(position)
        log._stdout(f'D{k} = {k}({n} + 1) / 10')

    return _interpolate(processed_data, position, stderr=stderr)


def percentile(raw_data: list[Number], k: int, stdout: bool = False, stderr: bool = False) -> float:
    if isinstance(k, bool) or not isinstance(k, int) or not (1 <= k <= 99):
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0005].',
                f'☝️ Reason: Constant k holds an invalid value. {k}',
                f'💡 Tip: Set its value to a valid value. 1 \u2264 k \u2264 99',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0005%5D.md'
            )
        raise ConstantError('Invalid constant. If you cannot figure out what went wrong, set stderr=True.')

    if len(raw_data) == 0:
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0008].',
                f'☝️ Reason: Given list is empty. {raw_data}',
                '💡 Tip: Give an array with data in it. Eg. [1, 2, 3, 4]',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0008%5D.md'
            )
        raise DataError("Raw data is empty. If you cannot figure out what went wrong, set stderr=True.")

    processed_data = sorted(raw_data)
    n = len(processed_data)
    position = k * (n + 1) / 100
    if stdout:
        log._stdout(position)
        log._stdout(f'P{k} = {k}({n} + 1) / 100')

    return _interpolate(processed_data, position, stderr=stderr)


def median(raw_data: list[Number], stdout: bool = False, stderr: bool = False) -> float:
    if len(raw_data) == 0:
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0008].',
                f'☝️ Reason: Given list is empty. {raw_data}',
                '💡 Tip: Give an array with data in it. Eg. [1, 2, 3, 4]',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0008%5D.md'
            )
        raise DataError("Raw data is empty. If you cannot figure out what went wrong, set stderr=True.")

    processed_data = sorted(raw_data)
    n = len(processed_data)
    position = (n + 1) / 2
    if stdout:
        log._stdout(processed_data)
        log._stdout(f'Position: {position}')

    return _interpolate(processed_data, position, stderr=stderr)

def mean(
    raw_data: list[Number],
    stdout: bool = False,
    stderr: bool = False,
) -> float:

    if not raw_data:
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0008].',
                f'☝️ Reason: Given list is empty. {raw_data}',
                '💡 Tip: Give an array with data in it. Eg. [1, 2, 3, 4]',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0008%5D.md'
            )
        raise DataError("Raw data is empty. If you cannot figure out what went wrong, set stderr=True.")

    output = sum(raw_data) / len(raw_data)

    if stdout:
        log._stdout(output)
    return output

def mode(
    raw_data: list[Number],
    k: int = 1,
    stdout: bool = False,
    stderr: bool = False
) -> list[Number]:

    if not raw_data:
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0008].',
                f'☝️ Reason: Given list is empty. {raw_data}',
                '💡 Tip: Give an array with data in it. Eg. [1, 2, 3, 4]',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0008%5D.md'
            )
        raise DataError("Raw data is empty. If you cannot figure out what went wrong, set stderr=True.")

    hashmap = {}

    for r in raw_data:
        if r not in hashmap:
            hashmap[r] = 0
        hashmap[r] += 1

    hashmap = sorted(hashmap.items(), key=lambda x: x[1], reverse=True)

    output = [value for value, _ in hashmap[:k]]

    if stdout:
        log._stdout(output)
    return output

def standard_deviation(
    raw_data: list[Number],
    mode: str,
    stdout: bool = False,
    stderr: bool = False
) -> float:
    mode = mode.lower()

    if not raw_data or (mode == 'sample' and len(raw_data) < 2):
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0008].',
                f'☝️ Reason: Given list is empty or contains only 1 observation. {raw_data}',
                '💡 Tip: Give an array with multiple data in it. Eg. \u2714: [1, 2, 3, 4]; \u2718: [] or [1].',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0008%5D.md'
            )
        raise DataError("Raw data is empty or contains only 1 observation. If you cannot figure out what went wrong, set stderr=True.")

    if mode not in ['sample', 'population']:
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0005].',
                f'☝️ Reason: The mode parameter contains an invalid mode. {mode}',
                f'💡 Tip: Make sure the mode is one of the following: {mode}.',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0005%5D.md'
            )

        raise ValueError(
            'The mode parameter contains an invalid mode. If you cannot figure out what went wrong, set stderr=True.'
        )


    sorted_data = sorted(raw_data)
    s_mean = mean(sorted_data)

    values = []

    for sd in sorted_data:
        values.append((sd - s_mean)**2)

    sum_of_values = sum(values) # Ps. I ran out of naming ideas


    s = math.sqrt(
        sum_of_values / (len(sorted_data) - (1 if mode == 'sample' else 0))
    )

    if stdout:
        log._stdout(s)
    return s