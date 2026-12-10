from scimatic.c_engineering.logic_gates import XOR, AND, OR
from .._logger import log

def half_adder(
	a: bool | int,
	b: bool | int,
	binary: bool = False,
	stdout: bool = False
) -> tuple[bool | int, bool | int]:
	SUM = XOR(a, b, binary=binary)
	COUT = AND(a, b, binary=binary)
	
	if stdout:
		log._stdout(f'SUM: {SUM}')
		log._stdout(f'COUT: {COUT}')
	return SUM, COUT

def full_adder(
	x: bool | int,
	y: bool | int,
	CIN: bool | int,
	binary: bool = False,
	stdout: bool = False
) -> tuple[bool | int, bool | int]:
	
	#First step produces 4 variables a, b, c, d
	a = XOR(y, CIN, binary=binary)
	b = AND(y, CIN, binary=binary)
	c = AND(y, x, binary=binary)
	d = AND(CIN, x, binary=binary)
	
	#Second step produces SUM and e
	SUM = XOR(a, x, binary = binary)
	e = OR(b, c, binary=binary)
	
	#Third step produces the carry-out(COUT)
	COUT = OR(d, e, binary=binary)
	
	if stdout:
		log._stdout(f'SUM: {SUM}')
		log._stdout(f'COUT: {COUT}')
	return SUM, COUT