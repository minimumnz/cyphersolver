# Hautefort, fr. 15567 f. 161r, lines 1–14

[Right page of view 167](https://gallica.bnf.fr/ark:/12148/btv1b90639282/f167.item).
Source gallica.bnf.fr / Bibliothèque nationale de France. See also the
[opening](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/4890,700,1750,430/max/0/default.jpg)
and [lines 10–13](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/5140,2450,2440,750/max/0/default.jpg).

Brice Dudout's two November passes with Claude marked signs under glosses
with !. Here the glosses were visible. On aligning pass 2 to the image,
37 of 45 such positions keep their label. The other eight are revised.
Run `python f161r/check.py` from the target for every difference, including
those outside the glosses. It joins 1+z, allows for the crossed group
on line 7 and aligns three clear words at one boundary on line 8.
The 369 cipher groups exclude dividers, two deletions or blots and the
clear words. The earlier [blind reading](../f161/reading_en.md), its
measurement and [review](earlier-review.json) stand separately.

[Literal output](decryption.tsv) uses key_hand1_v3.json unchanged.
The [French](reading_fr.txt) has 74 unbracketed words in 100 minimum
cipher positions. The other 26 comprise 25 conjectures and one gap of
unknown length. Angle brackets mark clear script. See the [English](reading_en.txt).

## Why spare the Huguenots suspicion?

The earlier translation already had the negative advice. After *pour ne*
and a blot, line 11 now gives `m S2 H O n & 8 L` → *hairrien*.
Compare the rounded open arch S2 with descending S3 in *cas* above,
and the angular L with the n of *tant* just to its right. With those two
shape decisions the key supplies *haïr rien* directly. The continuation
is *tant que l’in|isition*. Expanding the shallow hook v at the start
of line 12 as *qui* gives *l’Inquisition*. This remains a proposal.
The writer attributes the argument to Lesdiguières.

The next clause starts literally *or si tant est*. A similar hook
before l can give *qu’il*. Read *onasion* as *ocasion* and *senble*
as *semble*. Line 10 supplies an e in *qu’en*. The steep hook in
*Huguenotz* may represent final z as in *veuz* on line 3. The last s
on line 14 starts the word counted in [the continuation](../f161r-end/).
At the opening *duquel* refers back to Marquet, and C2 might give f
across *chi|[C2]re*.

## Two accounts of the same dispute

Compare [lines 3–4](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/4850,1040,1900,540/max/0/default.jpg)
and [the names](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/6250,900,2100,930/max/0/default.jpg)
with [fr. 15568 f. 208v](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f217.item),
[lines 9–13](../f208v/lines.tsv). The other hand names Maugiron
and describes going to the *feniere* to settle the quarrel of Glandaige
and Gouvernet. Here the parties occur in reverse order. The letters
appear to describe the same meeting. The meaning or location of
*feniere* remains open.

- Line 3 gives `b Q L H Q O 8` against `bowl 8 L H Q O 8` on 208v.10.
  The last five labels match and Q and 8 both give e. In revising
  `!q 8 H q` to `Q L H Q`, compare the short crossbars of Q and the
  descending L in *rien*. The second hand's bowl gives f elsewhere
  in *fort* and *fere*.
- Line 4 gives *lauoinctement*. Reading the thick X as p here fits
  the other hand's proposed *apoincter*. Line 5 has a crossbar on
  the e of Gouvernet. Codes 15 and 17 as *dit* and *sieur* remain tentative.
- Line 7 has a crossed 17 and *co* for proposed *ce*.
  [Line 8](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f167/6540,1630,1700,750/max/0/default.jpg)
  interrupts `15 17 9 8` with clear *Je vous diray*, followed by F
  (s) and *de la ... intelligence*. Compare the same intrusion after
  *Monsieur de* on [207v.5](../f207v/README.md)
  ([left page](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f216.item)).
  Neither the function of this phrase nor the missing name is secure.

## Does a tall diamond give g?

On 161r.5 *glandaiie* has H ^ Q where 208v.11 has H ^! 8.
The [second hand](../f207-209/SIGN-MAP.tsv) distinguishes a diamond
with a rising stroke. Try that distinction here without changing the key.
Using Python with Pillow, download the half-size views and run

```sh
for v in 165 167
do
  curl -fL "https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b90639282/f$v/full/pct:50/0/default.jpg" -o "/tmp/$v.jpg"
done
python f161r/stems.py /tmp/165.jpg /tmp/167.jpg
```

For all 15 diamonds on 158v and 161r the script takes a 49 × 88 pixel
tile at a manually chosen centre. It measures the height of the largest
eight-connected ink component touching the central 21 × 21 square.
The cutoffs are 25%, 35% and 45% of the local range below the brightest pixel.

| Line and group | Heights in pixels | Literal | Possible reading |
|---|---|---|---|
| 158v.5.27 | 82 / 80 / 67 | charie | charge |
| 161r.5.26 | 77 / 76 / 72 | glandaiie | Glandaige |
| 161r.24.21 | 76 / 41 / 32 | carmaiinole | Carmaignole |

The other twelve stay at or below 37 pixels. Compare *charge* on
158v.4. The third staff disappears at the darkest cutoff. Centres and
thresholds were chosen after reading the text, so this illustrates
the proposed distinction and cannot independently validate the names.
