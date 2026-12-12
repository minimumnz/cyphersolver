"""Replay a first-hand folio transcription with the repository's first-hand key."""
import argparse
import csv
import json
from pathlib import Path

folder = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--proposed', action='store_true', help='show candidate expansions in brackets')
parser.add_argument('--folio', choices=['f158r', 'f158v', 'f160r', 'f160v', 'f160v-end', 'f161r', 'f161r-end', 'f161v'], default='f161v')
args = parser.parse_args()
key = json.loads((folder.parent / 'key_hand1_v3.json').read_text())
if args.proposed:
    if args.folio == 'f158r':
        key['P2'] = '[tout?]'
    key.update({'C2': '[f/ff?]', '15': '[dit?]'})
    key.update({'14': '[fait?]', '17': '[sieur?]', 'y': '[m?]', '*': '[roi?]',
                '33': '[est?]', '32': '[mais?]', '◊': '[y?]'})

with (folder.parent / args.folio / 'lines.tsv').open() as source:
    for row in csv.DictReader(source, delimiter='\t'):
        output = []
        signs = row['signs'].split()
        if args.proposed and args.folio == 'f160r' and row['line'] == '14':
            # Compare 158r.18. Keep both figures separate in the literal replay.
            assert signs[7:17] == 'S 8 1 4 P X ^ O v W'.split()
            signs[9:11] = ['14']
        for sign in signs:
            if sign.startswith('clear-'):
                output.append('⟨' + sign[6:] + '⟩')
            elif sign in ('/', 'DEL'):
                output.append('|' if sign == '/' else '{del}')
            else:
                value = key.get(sign, '?')
                output.append(f'[{sign}]' if value == '?' else value)
        print(row['line'], ''.join(output), sep='\t')
