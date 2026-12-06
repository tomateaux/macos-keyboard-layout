<!-- SPDX-License-Identifier: MPL-2.0 -->
<!-- © 2019 Kirill Elagin <kirelagin@gmail.com> -->

macOS keyboard layout generator
================================

This small tool simplifies creating custom keyboard layouts for macOS.


Typography layouts
-------------------

_`misc:typo` for your MacBook._

This repository also contains everything needed to build a typography layout. The
typography layer is based on the [`typo` modifier from `xkeyboard-config`][typo-xkbd],
which in turn is based on the [Typography Layout by Ilya Birman][typo-birman].

[typo-xkbd]: https://gitlab.freedesktop.org/xkeyboard-config/xkeyboard-config/blob/master/symbols/typo
[typo-birman]: https://ilyabirman.net/projects/typography-layout/

You can build an English Typography layout by running:

* `PYTHONPATH=src python3 src/layouts/typo/english.py > english_typo.keylayout`

Then install it with:

* `cp english_typo.keylayout ~/Library/"Keyboard Layouts"/`

Cherokee look-alike layout
---------------------------

`ᎪᏴᏟ - ᏟᎻᎬᎡᎾᏦᎬᎬ` is a US QWERTY layout whose letter keys type visually similar
characters (`ᎪᏴᏟᎠᎬᎰᏀᎻᏆᎫᏦᏞᎷᏁᎾᏢQᎡᏚᎢᏌᏙᏔ᙭ᎩᏃ`), regardless of Shift or Caps Lock.
Option + letter types the ASCII lowercase letter, Option + Shift + letter the uppercase one.
Digits, symbols and Command shortcuts behave as on standard US QWERTY.

To have it listed under English in the input sources, install it as a bundle:

* `bin/bundle cherokee_latin`
* `cp -R cherokee_latin.bundle ~/Library/"Keyboard Layouts"/`

A plain `.keylayout` also works, but macOS lists it under “Others”:

* `PYTHONPATH=src python3 src/layouts/cherokee_latin/english.py > cherokee_latin.keylayout`

Bundles
--------

In addition to simple `.keylayout` files, macOS supports layout bundles.
The most important reason to distribute your layouts as bundles is that, apparently,
only in a bundle you can specify the language category for a layout; all
`.keylayout` layouts seem to always end in the “Others” group.

See the `bin/bundle` script that builds a bundle containing all typography layouts
defined in this project.
