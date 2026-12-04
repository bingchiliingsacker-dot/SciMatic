def diff(*args, stdout: bool = False):
    output = 0

    for i, a in enumerate(args):
        if i == 0:
            output = a
            continue
        output -= a

    if stdout:
        log._stdout(output)
    return output

def prod(*args, stdout: bool = False):
    output = 0

    for i, a in enumerate(args):
        if i == 0:
            output = a
            continue
        output *= a

    if stdout:
        log._stdout(output)
    return output

def truediv(*args, stdout: bool = False):
    output = 0
    for i, a in enumerate(args):
        if i == 0:
            output = a
            continue
        output /= a

    if stdout:
        log._stdout(output)
    return output

def floordiv(*args, stdout: bool = False):
    output = 0
    for i, a in enumerate(args):
        if i == 0:
            output = a
            continue
        output /= a

    if stdout:
        log._stdout(output)
    return output

def modulo(*args, stdout: bool = False):
    output = 0
    for i, a in enumerate(args):
        if i == 0:
            output = a
            continue
        output %= a

    if stdout:
        log._stdout(output)
    return output

