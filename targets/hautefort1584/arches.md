# The small arch before u

The sign at [207r.8.12](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f215.item)
looks like a sloping roof with a hook turning **up** at the left foot.
Compare [207v.8.12](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f216.item)
and [208v.6.22](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f217.item).
In an ordinary short diamond the lower left stroke generally turns down
toward the bottom point. The distinction is easiest to see on 207v.
The [earlier comparison](beck/transcription.tsv) gives i at both sites
on 207. All three previously had the label ^ in the collated rows.

Across the six folios, exactly five of those short forms immediately
precede a sign giving u under the frozen key. Here are all five.
Locations count signs from one within a line.

| Site | Earlier result | Reading now |
|---|---|---|
| 207r.5.10 | baiues, with 1 as b | Keep *[?bagues]*. This looks like the diamond in *depuis*. |
| 207r.8.12 | iuelque | *quelque peu de temps* |
| 207v.8.12 | esiuartes | *s’estant esquartés*, having drawn apart |
| 207v.20.7 | suiure | *suivre*, unchanged |
| 208v.6.22 | ce iuen est | *ce qu’en est* |

The three arches give q in different words, with both X and r for the
following u. Compare the separate T sign giving q before both of these
u signs in *cinquante* on 207r.6 and *que* on 209r.2. The reading
of *quelque* also uses B for *que*. See the [usage note on esquarter](f207v/README.md).
I use `arch` in the sign tables and [q] in the proposed replay. The
literal replay shows [arch]. The separate early test files are unchanged.

## Compare the shapes

Run `python arches.py` to check the inventory. With Pillow, run
`python arches.py /tmp/hautefort` to download the three half-size BnF
views if absent, write arches.png and report the closest matches.
The sheet includes every ^, ^! and arch from 207r.1–14, 207v.1–10 and
208v.1–10, plus the *suivre* control. Labels give folio and line.sign.

For each of the five signs compare the other 39 at square widths 27,
31 and 35 pixels. Count ink below grayscale thresholds 100, 140 and
180 separately. Translate one bitmap up to ten pixels each way in
both axes. Keep the largest Dice overlap, twice the shared ink count
divided by the sum of both ink counts.

At width 35 and threshold 140 each arch picks another arch (scores
.758, .700 and .758 in page order). The three together pick another
arch in 4 of 9 comparisons at width 27, 7 of 9 at 31 and 8 of 9 at
35. Neither control ever picks an arch. The sign in *baiues* picks
207r.7.29 every time. Narrow crops and dark thresholds lose part of
the upturn. These are repeated measurements of the same images.
The examples and feature were selected after reading the passages.
The three glosses rest on the combination of shape and context,
and the proposed sign class awaits review.

Source gallica.bnf.fr / Bibliothèque nationale de France.
