import math
from .errors import CaseError, TrigonometryError
from ..utils.convenient_utils import pi
from decimal import Decimal
from .._logger import log

def _validate_nonnegative(
    *args,
    stderr: bool = False
) -> None:

    for n in args:
        if n < 0:
            if stderr:
                log._stderr(
                    '💥 SciMatic failed [Scm-E0014].',
                    f'☝️ Reason: Negative dimension detected: {n}.',
                    '💡 Tip: Geometric dimensions must be nonnegative.',
                    '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0014%5D.md'
                )

            raise ValueError(
                'Given dimension is negative. '
                'If you cannot find out what went wrong, '
                'set stderr=True.'
            )

# Circle/spherical logic
def area_circle(
    r: Decimal,
    stdout: bool = False,
    stderr: bool = False
) -> Decimal:

    _validate_nonnegative(r, stderr=stderr)

    output = pi() * r**2

    if stdout:
        log._stdout(output)
    return output

def circumference_circle(
    r: Decimal,
    stdout: bool = False,
    stderr: bool = False
) -> Decimal:

    _validate_nonnegative(r, stderr=stderr)

    output = 2 * pi() * r

    if stdout:
        log._stdout(output)
    return output

def volume_circular(
    shape: str,  # Supports a cylinder, cone, sphere, and hemisphere
    *args: Decimal,
    stdout: bool = False,
    stderr: bool = False
) -> Decimal:

    shapes = ['cylinder', 'cone', 'sphere', 'hemisphere']
    
    shape = shape.lower()

    _validate_nonnegative(args, stderr=stderr)

    if shape not in shapes:
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0005].',
                '☝️ Reason: The shape parameter contains an invalid shape.',
                f'💡Tip: Shapes must be {','.join(shapes)}.',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0005%5D.md'
            )
        raise ValueError(f"Shapes must be {','.join(shapes)}. If you cannot figure out what went wrong, set stderr=True.")

    else:
        if shape == shapes[0]:
            if len(args) != 2:
                if stderr:
                    log._stderr(
                        '💥 SciMatic failed [Scm-E0006].',
                        '☝️ Reason: Cylinder needs exactly 2 arguments but got {len(args)}.',
                        '💡Tip: After the shapes argument and before the debug switches, give 2 values that are real numbers.',
                        '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0006%5D.md'
                    )
                raise ValueError(f'Cylinder needs 2 arguments, {len(args)} were given. If you cannot figure out what went wrong, set stderr=True.')

            output = pi() * args[0]**2 * args[1]

        elif shape == shapes[1]:
            if len(args) != 2:
                if stderr:
                    log._stderr(
                        '💥 SciMatic failed [Scm-E0006].',
                        '☝️ Reason: Cone needs exactly 2 arguments but got {len(args)}.',
                        '💡Tip: After the shapes argument and before the debug switches, give 2 values that are real numbers.',
                        '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0006%5D.md'
                    )
                raise ValueError(f'Cone needs 2 arguments, {len(args)} were given. If you cannot figure out what went wrong, set stderr=True.')

            output = Decimal('1') / Decimal('3') * pi() * args[0]**2 * args[1]

        elif shape == shapes[2]:
            if len(args) != 1:
                if stderr:
                    log._stderr(
                        '💥 SciMatic failed [Scm-E0006].',
                        '☝️ Reason: Sphere needs exactly 1 argument but got {len(args)}.',
                        '💡Tip: After the shapes argument and before the debug switches, give 1 value that is a real number.',
                        '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0006%5D.md'
                    )
                raise ValueError(f'Sphere needs 1 argument, {len(args)} were given. If you cannot figure out what went wrong, set stderr=True.')

            output = Decimal('4') / Decimal('3') * pi() * args[0]**3

        else:
            if len(args) != 1:
                if stderr:
                    log._stderr(
                        '💥 SciMatic failed [Scm-E0006].',
                        '☝️ Reason: Hemisphere needs exactly 1 argument but got {len(args)}.',
                        '💡Tip: After the shapes argument and before the debug switches, give 1 value that is a real number.',
                        '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0006%5D.md'
                    )
                raise ValueError(f'Hemisphere needs 1 argument, {len(args)} were given. If you cannot figure out what went wrong, set stderr=True.')

            output = Decimal('2') / Decimal('3') * pi() * args[0]**3

    if stdout:
        log._stdout(output)
    return output

# Triangle/Triangular logic
def perimeter_triangle(
    a: Decimal,
    b: Decimal,
    c: Decimal,
    stdout: bool = False,
    stderr: bool = False
) -> Decimal:

    # Error check
    _validate_nonnegative(a, b, c, stderr=stderr)

    output = a + b + c

    if stdout:
        log._stdout(output)
    return output

def area_triangle(
    b: Decimal,
    h: Decimal,
    stdout: bool = False,
    stderr: bool = False
) -> Decimal:

    _validate_nonnegative(b, h, stderr=stderr)

    output = Decimal('0.5') * b * h

    if stdout:
        log._stdout(output)
    return output

# Parallelogram logic
def perimeter_parallelogram(
    a: Decimal,
    b: Decimal,
    stdout: bool = False,
    stderr: bool = False
) -> Decimal:

    _validate_nonnegative(a, b, stderr=stderr)

    output = Decimal('2') * (a + b)

    if stdout:
        log._stdout(output)
    return output

def area_parallelogram(
    b: Decimal,
    h: Decimal,
    stdout: bool = False,
    stderr: bool = False
) -> Decimal:

    _validate_nonnegative(b, h, stderr=stderr)

    output = b * h

    if stdout:
        log._stdout(output)
    return output

# Trapezoid logic

def perimeter_trapezoid(
    a: Decimal,
    b: Decimal,
    c: Decimal,
    d: Decimal,
    stdout: bool = False,
    stderr: bool = False
) -> Decimal:

    _validate_nonnegative(a, b, c, d, stderr=stderr)

    output = a + b + c + d

    if stdout:
        log._stdout(output)
    return output

def area_trapezoid(
    a: Decimal,
    b: Decimal,
    h: Decimal,
    stdout: bool = False,
    stderr: bool = False
) -> Decimal:

    _validate_nonnegative(a, b, h, stderr=stderr)

    output = Decimal('1') / Decimal('2') * (a + b) * h

    if stdout:
        log._stdout(output)
    return output

# Square/quadrilateral logic

def perimeter_square(
    s: Decimal,
    stdout: bool = False,
    stderr: bool = False
) -> Decimal:

    _validate_nonnegative(s, stderr=stderr)

    output = Decimal('4') * s

    if stdout:
        log._stdout(output)
    return output

def area_square(
    s: Decimal,
    stdout: bool = False,
    stderr: bool = False
) -> Decimal:

    _validate_nonnegative(s, stderr=stderr)

    output = s**Decimal('2')

    if stdout:
        log._stdout(output)
    return output

# Rectangle logic

def perimeter_rect(
    l: Decimal,
    w: Decimal,
    stdout: bool = False,
    stderr: bool = False
) -> Decimal:

    _validate_nonnegative(l, w, stderr=stderr)

    output = Decimal('2') * (l + w)

    if stdout:
        log._stdout(output)
    return output

def area_rect(
    l: Decimal,
    w: Decimal,
    stdout: bool = False,
    stderr: bool = False
) -> Decimal:

    _validate_nonnegative(l, w, stderr=stderr)

    output = l * w

    if stdout:
        log._stdout(output)
    return output

# Polygon logic

def perimeter_polygon(
    n: Decimal,
    s: Decimal,
    stdout: bool = False,
    stderr: bool = False
) -> Decimal:

    _validate_nonnegative(n, s, stderr=stderr)

    output = n * s

    if stdout:
        log._stdout(output)
    return output

def area_polygon(
    P: Decimal,
    a: Decimal,
    stdout: bool = False,
    stderr: bool = False
) -> Decimal:

    _validate_nonnegative(P, a, stderr=stderr)

    output = Decimal('1') / Decimal('2') * P * a

    if stdout:
        log._stdout(output)
    return output

# Volume logic
def volume_cube(
    a: Decimal,
    stdout: bool = False,
    stderr: bool = False
) -> Decimal:

    _validate_nonnegative(a, stderr=stderr)

    output = a**Decimal('3')

    if stdout:
        log._stdout(output)
    return output

def volume_cuboid(
    l: Decimal,
    w: Decimal,
    h: Decimal,
    stdout: bool = False,
    stderr: bool = False
) -> Decimal:

    _validate_nonnegative(l, w, h, stderr=stderr)

    output = l * w * h

    if stdout:
        log._stdout(output)
    return output

def volume_prism(
    A: Decimal,
    h: Decimal,
    stdout: bool = False,
    stderr: bool = False
) -> Decimal:

    _validate_nonnegative(A, h, stderr=stderr)

    output = A * h

    if stdout:
        log._stdout(output)
    return output

def volume_pyramid(
    A: Decimal,
    h: Decimal,
    stdout: bool = False,
    stderr: bool = False
) -> Decimal:

    _validate_nonnegative(A, h, stderr=stderr)

    output = Decimal('1') / Decimal('3') * 	  A * h

    if stdout:
        log._stdout(output)
    return output



def sin_law(
    case: str,
    a: int | float,
    b: int | float,
    c: int | float,
    stdout: bool = False,
    stderr: bool = False
) -> tuple[float, float, float] | list[dict[str, float]] | None:

    cases = ['SAA', 'AAS', 'ASA', 'SSA']

    if case not in cases:
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0005].',
                '☝️ Reason: The case parameter contains an unknown case.',
                f'💡 Tip: The cases parameter must have these cases: {cases}.',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0005%5D.md'
            )
        raise CaseError(f'Parameter \'case\' must be: {cases}. If you cannot figure out what went wrong, set stderr=True.')

    known_items = [a, b, c]

    if any(var <= 0 for var in known_items):
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0003].',
                f'☝️ Reason: A known value is imaginary: {known_items}.',
                f'💡 Tip: The known value must be real; \u211d represents the set of real numbers.',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0003%5D.md'
            )
        raise ValueError('Triangle values must be \u211deal. If you cannot figure out what went wrong, set stderr=True.')

    for i, var in enumerate(known_items):
        if not isinstance(var, (int, float)):
            if stderr:
                log._stderr(
                    '💥 SciMatic failed [Scm-E0005].',
                    f'☝️ Reason: A variable is neither an integer nor float: Parameter {i + 1} = {var}.',
                    f'💡 Tip: Change the value to a real number.',
                    '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0005%5D.md'
                )
            raise ValueError('Invalid variables. If you cannot figure out what went wrong, set stderr=True.')

    if case == cases[1]:
        a, c = c, a
        case = cases[0]

    if case == cases[0]:
        B = 180 - (b + c)

        A = c
        C = b

        sidec = (a * math.sin(math.radians(C))) / (math.sin(math.radians(A)))

        sideb = (a * math.sin(math.radians(B))) / (math.sin(math.radians(A)))

        if stdout:
            log._stdout(f'Angle B: {B}, Side C: {sidec}, Side B: {sideb}')
        return B, sidec, sideb

    elif case == cases[2]:
        A = 180 - (a + c)

        B = c
        C = a

        sidec = (b * math.sin(math.radians(C))) / (math.sin(math.radians(A)))

        sideb = (b * math.sin(math.radians(B))) / (math.sin(math.radians(A)))

        if stdout:
            log._stdout(f'Angle A: {A}, Side C: {sidec}, Side B: {sideb}')
        return A, sidec, sideb

    else:
        A = c

        try:
            B1 = math.degrees(math.asin((b * math.sin(math.radians(A))) / a))
        except ValueError:
            if stderr:
                log._stderr(
                    '💥 SciMatic failed [Scm-E0007].',
                    f'☝️ Reason: Arcsine must satisfy the condition that -1 \u2264 x \u2264 1. The given was {(b * math.sin(math.radians(A))) / a}.',
                    '💡 Tip: Adjust certain values to where (b \u00d7 math.sin(math.radians(A))) \u00f7 a meets the condition -1 \u2264 x \u2264 1.',
                    '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0007%5D.md'
                )

            raise TrigonometryError(
                f'Arcsine value does not follow Arcsine rule {(b * math.sin(math.radians(A))) / a}. '
                f'If you cannot figure out what went wrong, set stderr=True.'
            )

        B2 = 180 - B1

        valid_case = [False, False]

        if A + B1 < 180:
            valid_case[0] = True

        if A + B2 < 180:
            valid_case[1] = True

        output1 = []
        output2 = []

        for i, triangle in enumerate(valid_case):
            if not triangle:
                continue

            B = B1 if i == 0 else B2

            C = 180 - (A + B)

            sideb = (a * math.sin(math.radians(B))) / (math.sin(math.radians(A)))

            if i == 0:
                output1.append({
                'angle B': B1,
                'angle C': C,
                'side b': sideb
                })
            else:
                output2.append({
                'angle B': B2,
                'angle C': C,
                'side b': sideb
                })

        outputs = []

        outputs.extend(output1)
        outputs.extend(output2)

        if stdout:
            log._stdout(outputs)
        return outputs


def cos_law(
    case: str,
    a: int | float,
    b: int | float,
    c: int | float,
    stdout: bool = False,
    stderr: bool = False
) -> tuple[float, float, float] | None:

    cases = ['SSS', 'SAS']

    if case not in cases:
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0005].',
                '☝️ Reason: The case parameter contains an unknown case.',
                f'💡 Tip: The cases parameter must have these cases: {cases}.',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0005%5D.md'
            )
        raise CaseError(f'Parameter \'case\' must be: {cases}. If you cannot figure out what went wrong, set stderr=True.')

    known_items = [a, b, c]

    if any(var <= 0 for var in known_items):
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0003].',
                f'☝️ Reason: A known value is imaginary: {known_items}.',
                f'💡 Tip: The known value must be real; \u211d represents the set of real numbers.',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0003%5D.md'
            )
        raise ValueError('Triangle values must be \u211deal. If you cannot figure out what went wrong, set stderr=True.')

    for i, var in enumerate(known_items):
        if not isinstance(var, (int, float)):
            if stderr:
                log._stderr(
                    '💥 SciMatic failed [Scm-E0005].',
                    f'☝️ Reason: A variable is neither an integer nor float: Parameter {i + 1} = {var}.',
                    f'💡 Tip: Change the value to a real number.',
                    '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0005%5D.md'
                )
            raise ValueError('Invalid variables. If you cannot figure out what went wrong, set stderr=True.')

    if case == cases[0]:
        if a + b <= c or a + c <= b or b + c <= a:
            if stderr:
                log._stderr(
                    '💥 SciMatic failed [Scm-E0007].',
                    f'☝️ Reason: The given side lengths cannot form a valid triangle: {a}, {b}, {c}.',
                    '💡 Tip: The sum of any two side lengths must be greater than the remaining side.',
                    '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0007%5D.md'
                )

            raise TrigonometryError(
                f'Invalid triangle side lengths: {a}, {b}, {c}. The sum of any two sides must exceed the third side. '
                'If you cannot figure out what went wrong, set stderr=True.'
            )

        A = math.degrees(math.acos((b**2 + c**2 - a**2) / (2 * b * c)))
        B = math.degrees(math.acos((a**2 + c**2 - b**2) / (2 * a * c)))

        C = 180 - (A + B)

        if stdout:
            log._stdout(f'Angle A: {A}, Angle B: {B}, Angle C: {C}')
        return A, B, C

    else:
        C = b
        sidec = math.sqrt(a**2 + c**2 - 2 * a * c * math.cos(math.radians(C)))

        acos_arg = (c**2 + sidec**2 - a**2) / (2 * c * sidec)
        acos_arg = max(-1.0, min(1.0, acos_arg))
        A = math.degrees(math.acos(acos_arg))

        B = 180 - (A + C)

        if stdout:
            log._stdout(f'Side c: {sidec}, Angle A: {A}, Angle B: {B}')
        return sidec, A, B
