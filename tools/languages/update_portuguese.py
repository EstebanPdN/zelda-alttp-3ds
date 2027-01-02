#!/usr/bin/env python3
"""Apply the Brazilian Portuguese corrections to an existing pt.bps.

  update_portuguese.py USA.sfc platform/3ds/romfs/languages/pt.bps

Builds the Portuguese cartridge from the patch, corrects it in memory and
rewrites the patch. Running it again changes nothing. It stops, leaving the
patch as it was, if a text is not the expected one or does not fit.
"""
import sys
import zlib
from pathlib import Path

import quality_text as text
from complete_text import compress, decompress, offset
from make_bps import apply, make

# Message number: [(current text, corrected text)]. {3} starts the third line.
MESSAGES = {
    # Game over and start location menus
    3: [('Não Salva e Continua', 'Continuar sem salvar'),
        ('Salva e Continua', 'Salvar e continuar'),
        ('Salva e Sai', 'Salvar e sair')],
    388: [('Inicia da casa de', 'Começar na casa de'),
          ('Inicia do Santuário', 'Começar no Santuário')],
    389: [('Inicia da casa de', 'Começar na casa de'),
          ('Inicia do Santuário', 'Começar no Santuário'),
          ('Inicia da Caverna da Montanha', 'Começar na Montanha')],
    # "Masmorra" for dungeons, as in the port's menus
    29: [('do calabouço', 'da masmorra')],
    31: [('no calabouço', 'na masmorra')],
    32: [('no calabouço', 'na masmorra')],
    53: [('calabouços cheios', 'masmorras cheias')],
    95: [('do calabouço', 'da masmorra')],
    96: [('do calabouço', 'da masmorra')],
    108: [('chave mestre do{3}calabouço', 'chave mestra da{3}masmorra')],
    192: [('dos calabouços', 'das masmorras')],
    194: [('deste calabouço', 'desta masmorra')],
    196: [('neste calabouço{3}gelado', 'nesta masmorra{3}gelada')],
    198: [('Nos calabouços', 'Nas masmorras'), ('do calabouço', 'da masmorra')],
}

# The item menu's "READ" ability: LER becomes LÊ, like FALA, PUXA and CORRE.
# The menu font has no Ê, so it is drawn in a tile that nothing else uses.
READ_WORD = 0x8df979
LER = [0x2d5b, 0x2d54, 0x2d61]
LE = [0x2d5b, 0x2d6d, 0x2cf5]
FONT_SHEET = 115 + 0x69
E_CIRCUMFLEX_TILE = 0x6d
E_CIRCUMFLEX = ['...##...',
                '..#..#..',
                '.######.',
                '.#......',
                '.####...',
                '.#......',
                '.######.',
                '........']


def correct_messages(rom):
    chars, words = text.CHARS['pt'], text.dictionary(rom)
    widths = rom[text.FONT_WIDTHS:text.FONT_WIDTHS + 0x67]
    messages, _, end = text.read_messages(rom)
    for number, changes in MESSAGES.items():
        message = text.to_text(text.expand(messages[number], words), chars)
        for old, new in changes:
            if old not in message and new not in message:
                raise ValueError('message %d has neither %r nor %r' % (number, old, new))
            message = message.replace(old, new)
        tokens = text.from_text(message, chars)
        if text.width_over(tokens, widths):
            raise ValueError('message %d does not fit the box' % number)
        messages[number] = text.compress(tokens, words)
    text.write_messages(rom, messages, text.free_end(rom, end))


def correct_read_ability(rom):
    at = offset(READ_WORD)
    word = [int.from_bytes(rom[at + i:at + i + 2], 'little') for i in (0, 2, 4)]
    if word == LE:
        return
    if word != LER:
        raise ValueError('the READ ability is not LER')
    rom[at:at + 6] = b''.join(tile.to_bytes(2, 'little') for tile in LE)

    start = offset(rom[0x4f80 + FONT_SHEET] << 16 | rom[0x505f + FONT_SHEET] << 8 | rom[0x513e + FONT_SHEET])
    sheet, size = decompress(rom[start:], 0x800)
    # Two-bit pixels: 2 is the letter, 3 its background.
    sheet[E_CIRCUMFLEX_TILE * 16:E_CIRCUMFLEX_TILE * 16 + 16] = b''.join(
        bytes([sum((c == '.') << 7 - x for x, c in enumerate(row)), 0xff]) for row in E_CIRCUMFLEX)
    packed = compress(sheet)
    # The sheet may grow into the 0xff filler that follows it.
    if any(byte != 0xff for byte in rom[start + size:start + len(packed)]):
        raise ValueError('no room for the menu font')
    rom[start:start + max(size, len(packed))] = packed.ljust(size, b'\xff')


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    usa, path = Path(sys.argv[1]).read_bytes(), Path(sys.argv[2])
    patch = path.read_bytes()
    if zlib.crc32(usa).to_bytes(4, 'little') != patch[-12:-8]:
        raise SystemExit('The first file is not the unheadered USA ROM of this patch')
    rom = bytearray(apply(usa, patch))
    before = bytes(rom)
    correct_messages(rom)
    correct_read_ability(rom)
    if rom == before:
        print('%s is already up to date' % path)
        return
    updated = make(usa, bytes(rom))
    if apply(usa, updated) != rom:
        raise ValueError('the new patch does not rebuild the cartridge')
    path.write_bytes(updated)
    print('%s updated: %d bytes' % (path, len(updated)))


if __name__ == '__main__':
    main()
