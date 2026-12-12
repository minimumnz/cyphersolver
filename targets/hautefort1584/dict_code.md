# Code 15 and two passages spelling out dict

The second hand uses 15 twenty times. The [original key notes](f207-209/KEY-JUSTIFICATION.tsv)
tentatively give l, possibly the initial of Lesdiguières. [Issue 999](https://github.com/dbourdeau/cyphersolver/issues/999)
and [Beck](https://github.com/dbourdeau/cyphersolver/pull/1015) proposed *dit*.
Two passages give a way to test the proposal without supplying the name
or the word to be inserted. The writer sometimes spells out the word in
the same surroundings. Both spellings include c.

| Coded sites, folio.line.sign | Shared surroundings | Spelled-out group |
|---|---|---|
| 208r.2.14, 208r.14.8, 208v.12.20 | le … esdiguie | [208r.20.19–22](f208r/lines.tsv) `a H z q` |
| 207r.18.8, 207v.18.21 | le … 17 desdigu | [208v.4.26–29](f208v/lines.tsv) `9 H z q` |

Compare [the lower part of the right page, view 216](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f216.item)
and [the upper left page, view 217](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f217.item).
The first line of evidence is particularly compact. On 208r.20 the writer
uses 15 before Calignon, then writes *me dict que le dict Esdiguières*.
The two spelled-out words there use K and q respectively for t. On
208v.4 the other d sign precedes the same i, c, t sequence. The comparison
leaves 17 opaque, so it works without assuming *sieur*.

## Reproduce the comparison

Run `python dict_code.py` in this directory. Read the sign columns in
both hands with their separate frozen keys. Keep only single letters,
treat 17 as a token matching itself, and suppress all other two-digit
groups. Search within each sign file across line breaks. For every
two-digit group take two preceding signs and eight following signs.
Skip incomplete or unresolved surroundings. At every offset of every
file try the same surroundings separated by zero to eight spelled-out
letters. The program reads no editorial French.

* Of 64 eligible groups, 16 are second-hand 15. Five match, all with
  *dict*. These are five uses of **two** witnesses, all concerning the
  same man. The other eleven give no match. Four further sites lack
  usable surroundings.
* The first hand supplies one more *dict* match at 161r.6.3 and an
  empty match at 161v.2.32 before *bastilon*. An optional epithet
  can disappear when the name recurs. No first-hand text is changed.
* Shortening the right side to six signs admits one additional match,
  16 against *re* at 207v.12.5. Extending it to ten removes the empty
  match. All five second-hand *dict* matches persist.

## Applying the reading

Of the twenty second-hand groups, thirteen follow *le*, four *au* and
one *du*. The remaining two are on [207v](f207v/lines.tsv). On line 18
the next sign Q supplies the e of *sa dicte Altesse*. On line 10 the
two groups in `15 G r 15` give *dict au dict*, the first a reporting
verb and the second referring back to Lesdiguières. The verb also has a
spelled-out parallel in *me dict* on 208r.20.

The edition expands the code consistently as *dict*. The abbreviation
alone cannot distinguish *dit* from *dict* in every instance. The
spelling is editorial. The reading assumes one value throughout this
hand. The [literal replay](f209v/replay.py) still gives the original l,
and its `--proposed` option prints [dict]. This change concerns the
twenty glosses, with no new letters credited to the frozen key.
