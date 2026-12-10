from .._logger import log

SEGMENTS = {
    # Numbers
    '0': (1, 1, 1, 1, 1, 1, 0),
    '1': (0, 1, 1, 0, 0, 0, 0),
    '2': (1, 1, 0, 1, 1, 0, 1),
    '3': (1, 1, 1, 1, 0, 0, 1),
    '4': (0, 1, 1, 0, 0, 1, 1),
    '5': (1, 0, 1, 1, 0, 1, 1),
    '6': (1, 0, 1, 1, 1, 1, 1),
    '7': (1, 1, 1, 0, 0, 0, 0),
    '8': (1, 1, 1, 1, 1, 1, 1),
    '9': (1, 1, 1, 1, 0, 1, 1),

    # Letters
    'A': (1, 1, 1, 0, 1, 1, 1),
    'B': (0, 0, 1, 1, 1, 1, 1),
    'C': (1, 0, 0, 1, 1, 1, 0),
    'D': (0, 1, 1, 1, 1, 0, 1),
    'E': (1, 0, 0, 1, 1, 1, 1),
    'F': (1, 0, 0, 0, 1, 1, 1),

    'G': (1, 0, 1, 1, 1, 1, 0),
    'H': (0, 1, 1, 0, 1, 1, 1),
    'I': (0, 1, 1, 0, 0, 0, 0),
    'J': (0, 1, 1, 1, 0, 0, 0),
    'K': (0, 0, 0, 0, 1, 1, 1),
    'L': (0, 0, 0, 1, 1, 1, 0),

    'M': (0, 0, 1, 0, 1, 1, 0),
    'N': (0, 0, 1, 0, 1, 0, 1),
    'O': (1, 1, 1, 1, 1, 1, 0),
    'P': (1, 1, 0, 0, 1, 1, 1),
    'Q': (1, 1, 1, 0, 0, 1, 1),
    'R': (0, 0, 0, 0, 1, 0, 1),

    'S': (1, 0, 1, 1, 0, 1, 1),
    'T': (0, 0, 0, 1, 1, 1, 1),
    'U': (0, 1, 1, 1, 1, 1, 0),
    'V': (0, 1, 1, 1, 1, 1, 0),
    'W': (0, 1, 1, 1, 1, 1, 0),
    'X': (0, 1, 1, 0, 1, 1, 1),
    'Y': (0, 1, 1, 0, 0, 1, 1),
    'Z': (1, 1, 0, 1, 1, 0, 1),

    # Special
    '_': (0, 0, 0, 1, 0, 0, 0),
    '-': (0, 0, 0, 0, 0, 0, 1)
}

'''
Format for 7-segment display:
			___a___
			|			|
			f			b
			|__g___|
			|		    |
			e	 	 c
			|__d___|	
'''

def display_to_7seg(
	character: str,
	binary: bool = False,
	stdout: bool = False
) -> tuple:
	
	try:
		value = SEGMENTS[character.upper()]
	except KeyError as e:
		if stdout:
			print(f'Key is not found {e}')
			print('---AVAILABLE-CHARACTERS---')
			for key in SEGMENTS.keys():
				print(key)
		return (0, 0, 0, 0, 0, 0, 0)
	
	output = tuple(bool(x) for x in value)
	
	if binary:
		if stdout:
			print(value)
		return value
	
	if stdout:
		log._stdout(output)
	return output