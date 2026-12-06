# SPDX-License-Identifier: MPL-2.0

# Latin letters replaced by visually similar characters
# (mostly Cherokee, plus U+166D for X; Q stays ASCII).

from layers import english


LATIN = 'abcdefghijklmnopqrstuvwxyz'
LOOKALIKE = 'ᎪᏴᏟᎠᎬᎰᏀᎻᏆᎫᏦᏞᎷᏁᎾᏢQᎡᏚᎢᏌᏙᏔ᙭ᎩᏃ'
assert len(LATIN) == len(LOOKALIKE)

_char = dict(zip(LATIN, LOOKALIKE))

# Same output with and without Shift / Caps Lock.
alpha = {k: _char[v] for k, v in english.alpha.items()}
