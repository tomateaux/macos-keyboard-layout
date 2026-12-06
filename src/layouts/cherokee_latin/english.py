# SPDX-License-Identifier: MPL-2.0

# US QWERTY where letters type Cherokee look-alikes.
#
# * Letters: the look-alike, regardless of Shift / Caps Lock
# * Digits and symbols: standard US
# * Option + letter: ASCII lowercase; Option + Shift + letter: ASCII uppercase
# * Option + other keys: the Typography layer, as in the English typo layout
# * Command (without Control): plain US QWERTY, so shortcuts keep working
# * Control: control characters, as in the typo layouts

from collections import OrderedDict

from key_map import IdMap
from layers import cherokee_latin, control, english, typo
from layout import Layout
from maps import other, special


ascii_lower = english.alpha
ascii_upper = {k: v.upper() for k, v in english.alpha.items()}

(id_special, id_other) = map(IdMap, [special.id_char, other.id_char])
( id_look,
  id_ascii, id_Ascii,
  id_numsym, id_Numsym,
  id_typo, id_Typo,
  id_control ) = map(IdMap.from_keymap,
[ cherokee_latin.alpha,
  ascii_lower, ascii_upper,
  english.numsym, english.numsym_shifted,
  typo.normal, typo.shifted,
  control.chars])

levels = OrderedDict([
  ('', id_special | id_other | id_look | id_numsym),
  ('anyShift', id_special | id_other | id_look | id_Numsym),

  ('caps', id_special | id_other | id_look | id_numsym),
  ('caps anyShift', id_special | id_other | id_look | id_Numsym),

  ('anyOption caps?', id_special | id_typo | id_ascii),
  ('anyOption anyShift caps?', id_special | id_Typo | id_Ascii),

  ('command caps? anyOption?', id_special | id_other | id_ascii | id_numsym),
  ('command anyShift caps? anyOption?', id_special | id_other | id_Ascii | id_Numsym),

  ('command? anyControl anyShift? caps? anyOption?', id_special | id_other | id_control),
])

layout = Layout(
  126, -19413, 'cherokee_latin.en', 'en', 'ᎪᏴᏟ - ᏟᎻᎬᎡᎾᏦᎬᎬ',
  levels)

if __name__ == '__main__':
  print('\n'.join(layout.yield_xml()))
