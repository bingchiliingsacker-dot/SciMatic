from math import sqrt, cos

from .._logger import log

def impulse(
    force: int | float,
    initial_time: int | float,
    final_time: int | float,
    stdout: bool = False,
    stderr: bool = False
) -> tuple[int | float, int | float] | int | float:
    if initial_time >= final_time:
        if stderr:
            log._stderr(
                '💥 SciMatic failed [Scm-E0015].',
                f'☝️ Reason: Initial time is greater than final time {initial_time} > {final_time}.',
                '💡 Tip: Set the initial time to where it is less than the final time.',
                '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0015%5D.md'
            )
        raise ValueError('Initial time is greater than final time. If you cannot find what went wrong, set stderr=True.')

    delta_t = final_time - initial_time

    J = force * delta_t

    if stdout:
        log._stdout(f'Impulse: {J}N•s')

    return J


class Mechanics:
    def __init__(self, mass: float, stderr: bool = False):
        self.mass = mass

        if self.mass <= 0:
            if stderr:
                log._stderr(
                    '💥 SciMatic failed [Scm-E0014].',
                    '☝️ Reason: Variable mass is not a positive number.',
                    '💡 Tip: Change the mass to where it is a positive number.',
                    '🔗 Link: https://github.com/bingchiliingsacker-dot/IDS-Archive/blob/main/errors/SciMatic/%5BScm-E0014%5D.md'
                )

            raise ValueError('Mass variable is not a real number. If you cannot find out what went wrong, set stderr=True.')

    def momentum(
        self,
        velocity: int | float,
        stdout: bool = False
    ) -> int | float | None:
        p = self.mass * velocity

        if stdout:
            log._stdout(f'Momentum: {p}kg•m/s')
        return p

    def kinetic_energy(
            self,
            velocity: int | float,
            stdout: bool = False
    ) -> int | float:
        output = 1 / 2 * self.mass * velocity**2

        if stdout:
            log._stdout(f'Kinetic Energy: {output}J')
        return output

    def potential_energy(
            self,
            h: int | float,
            gravity: int | float = 9.80665,
            stdout: bool = False
    ) -> int | float:
        output = self.mass * gravity * h

        if stdout:
            log._stdout(f'Potential Energy: {output}J')
        return output

    def force(
            self,
            acceleration: int | float,
            stdout: bool = False
    ) -> int | float:
        output = self.mass * acceleration

        if stdout:
            log._stdout(f'Force: {output}N')
        return output

    def mass_energy(
        self,
        stdout: bool = False
    ) -> int | float:

        output = self.mass * 299_792_458**2

        if stdout:
            log._stdout(f'Energy: {output}J')
        return output

    def KE_velocity(
            self,
            KE: int | float,
            stdout: bool = False
    ) -> int | float:

        output = sqrt(2 * KE / self.mass)
        if stdout:
            log._stdout(f'Velocity: {output}m/s')
        return output

    def weight(
        self,
        gravity: int | float = 9.80665,
        stdout: bool = False
    ) -> int | float:

        output = self.mass * gravity

        if stdout:
            log._stdout(f'Weight: {output}N')
        return output

    def grav_force(
        self,
        obj_mass: int | float,
        r: int | float,
        stdout: bool = False
    ) -> int | float:

        G = 6.67430 * 10**-11

        output = G * (self.mass * obj_mass) / r**2
        if stdout:
            log._stdout(f'Gravitational Force: {output}N')
        return output

def work(
    force: int | float,
    displacement: int | float,
    angle: int | float = 0.0,
    stdout: bool = False
) -> int | float:
    if angle == 0:
        W = force * displacement
    else:
        W = force * displacement * cos(angle)

    if stdout:
        log._stdout(f'Work: {W}J')
    return W