from typing import AsyncGenerator
from ..rs_scimatic import flicker
import asyncio
from .._logger import log

def delay(
    vecbools: list[bool],
    binary: bool = False,
    stdout: bool = False
) -> list[bool | int]:

    output = flicker.flick(vecbools, binary)
    
    if stdout:
        log._stdout(output)
    return output

async def pulse(
    vecbools: list[bool],
    iterations: int,
    time_interval: float,
    binary: bool = False
) -> AsyncGenerator[list[bool | int], None]:

    state = vecbools

    for i in range(iterations):
        state = flicker.flick(state, False)
        output = [int(b) for b in state] if binary else state
        yield output
        if i < iterations - 1:
            await asyncio.sleep(time_interval)
