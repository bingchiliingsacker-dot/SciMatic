from ..._logger import log

def convert_temp(
    t: float, te_sym1: str,
    te_sym2: str,
    stdout: bool = False,
    stderr: bool = False,
) -> float:

    te_sym1 = te_sym1.lower()
    te_sym2 = te_sym2.lower()

    if te_sym1 not in ['c', 'f', 'k', 'r', 're']:
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0005].',
                '☝️ Reason: Temperature unit does not exist or is not supported (parameter te_sym1).',
                '💡 Tip: The supported temperatures are as follow: Celsius(c), Fahrenheit(f), Kelvin(k), Rankine(r), '
                'Reamur(re)',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0005%5D.md'
            )
        raise ValueError('SI unit for temperature not found (parameter te_sym1). If you cannot find what caused this, set stderr=True.')
    elif te_sym2 not in ['c', 'f', 'k', 'r', 're']:
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0005].',
                '☝️ Reason: Temperature unit does not exist or is not supported (parameter te_sym2).',
                '💡 Tip: The supported temperatures are as follow: Celsius(c), Fahrenheit(f), Kelvin(k), Rankine(r), '
                'Reamur(re)',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0005%5D.md'
            )
        raise ValueError('SI unit for temperature not found (parameter te_sym1). If you cannot find what caused this, set stderr=True.')

    if te_sym1 == 'c':
        if te_sym2 == 'c':
            result = t
        elif te_sym2 == 'f':
            result = t * 9/5 + 32
        elif te_sym2 == 'k':
            result = t + 273.15
        elif te_sym2 == 'r':
            result = t * 9/5 + 491.67
        else:
            result = t * 4/5
    elif te_sym1 == 'f':
        if te_sym2 == 'f':
            result = t
        elif te_sym2 == 'c':
            result = (t - 32) * 5/9
        elif te_sym2 == 'k':
            result = (t - 32) * 5/9 + 273.15
        elif te_sym2 == 'r':
            result = t + 459.67
        else:
            result = (t - 32) * 4/9
    elif te_sym1 == 'k':
        if te_sym2 == 'k':
            result = t
        elif te_sym2 == 'c':
            result = t - 273.15
        elif te_sym2 == 'f':
            result = (t - 273.15) * 9/5 + 32
        elif te_sym2 == 'r':
            result = t * 9/5
        else:
            result = (t - 273.15) * 4/5
    elif te_sym1 == 'r':
        if te_sym2 == 'r':
            result = t
        elif te_sym2 == 'c':
            result = (t - 491.67) * 5/9
        elif te_sym2 == 'f':
            result = t - 459.67
        elif te_sym2 == 'k':
            result = t * 5/9
        else:
            result = (t - 491.67) * 4/9
    else:
        if te_sym2 == 're':
            result = t
        elif te_sym2 == 'c':
            result = t * 5/4
        elif te_sym2 == 'f':
            result = t * 9/4 + 32
        elif te_sym2 == 'k':
            result = t * 5/4 + 273.15
        else:
            result = t * 9/4 + 491.67

    if stdout:
        log._stdout(f'{t}{te_sym1} -> {result}{te_sym2}')
    return result