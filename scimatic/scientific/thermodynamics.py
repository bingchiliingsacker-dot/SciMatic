from math import isclose
from .._logger import log

def boyles_law(
    initial_pressure: int | float,
    initial_volume: int | float,
    final_pressure: int | float | None = None,
    final_volume: int | float | None = None,
    stdout: bool = False,
    stderr: bool = False
) -> int | float:

    if final_pressure is None and final_volume is None:
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0004].',
                '☝️ Reason: Boyles law requires a final pressure and final volume given.',
                '💡 Tip: Give a final pressure and final volume value to the formula.',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0004%5D.md'
            )
        raise ValueError(
            'Neither a final pressure nor a final volume were given. '
            'If you cannot find out what caused this, set stderr=True.'
        )

    if final_pressure is None:
        final_pressure = initial_pressure * initial_volume / final_volume
        if stdout:
            log._stdout(final_pressure)
        return final_pressure
    elif final_volume is None:
        final_volume = initial_pressure * initial_volume / final_pressure
        if stdout:
            log._stdout(final_volume)
        return final_volume
    else:
        if stdout:
            log._stdout(f'P₁V₁ = P₂V₂ is {isclose(initial_pressure * initial_volume, final_pressure * final_volume)}!')
        return isclose(initial_pressure * initial_volume, final_pressure * final_volume)

def ideal_gas_law(
    P: int | float | None = None,
    V: int | float | None = None,
    n: int | float | None = None,
    T: int | float | None = None,
    R: int | float | None = 8.31446261815324,
    stdout: bool = False,
    stderr: bool = False
) -> None | bool | float:
    nones = [P, V, T, R, n]

    # Checks how many values are None
    iterations = 0
    for no in nones:
        if no is None:
            iterations += 1
            continue

    # All values given case
    if iterations == 0:
        if stdout:
            print(f'PV = nTR is {isclose(P * V, n * R * T)}!')
        return isclose(P * V, n * R * T)
    elif iterations > 1:
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0004].',
                '☝ Reason: Ideal Gas law requires all values except 1 having an integer or float, you got multiple unknown values.',
                '💡 Tip: Of all the parameters, only leave out 1 parameter, or give all parameters a value.',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0004%5D.md'
            )
        raise ValueError(
            'Multiple unknown values were given. '
            'If you cannot find out what caused this, set stderr=True.'
        )

    if P is None:
        P = n * R * T / V
        if stdout:
            log._stdout(f'{P}Pa')
        return P
    elif V is None:
        V = n * R * T / P
        if stdout:
            log._stdout(f'{V}m^3')
        return V
    elif n is None:
        n = P * V / (R * T)
        if stdout:
            log._stdout(f'{n}g/mol')
        return n
    elif T is None:
        T = P * V / (n * R)
        if stdout:
            log._stdout(f'{T}K')
        return T
    elif R is None:
        R = P * V / (n * T)
        if stdout:
            log._stdout(f'{R}J/(mol*K)')
        return R