# Cinquante mil escus en deniers

[View 215, right](https://gallica.bnf.fr/ark:/12148/btv1b9063927n/f215.item)
· [Detail of lines 5–7](https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f215/7580,2490,990,790/max/0/default.jpg)
· [Sign rows](lines.tsv)

The earlier [Beck transcription](../beck/transcription.tsv) gives *escut*.
The [previous edition](earlier-review.json) marked *escus* conjectural
because the dark knot at 6.27 could be S or K. The two shapes share a
loop at the top left. K has another loop or sweep on the right, extending
below the foot. Compare the adjacent S and K in *Ast* at 10.9–10.
The disputed sign ends level with its left foot. Read S. With the existing
key the end of line 6 from sign 11 and the first two signs of line 7
now give *cinquantemilescusendeniers*. The literal output gains one s.

## Check the lower stroke

From this directory run `python escus.py` to check the inventory and text.
With Pillow and curl, `python escus.py /tmp/hautefort-cash` also downloads
the BnF image at 50% and produces escus.png. The first tile is 6.27.
The rest show every other S and K through line 14, grouped by label.
The labels give line, sign and range of vertical differences in pixels.

The centres were marked by hand. Within the lower 31 rows from each
centre, measure the deepest ink at horizontal offsets 0 through 25, minus
the deepest ink at offsets −19 through −8. Positive means lower on the
right. Repeat with the centre moved up to two pixels horizontally either
way and grey cutoffs 160, 170, 180, 190 and 200 on a 0–255 scale.
These are sensitivity checks on one scan.

| Sample | S range | K range |
| --- | --- | --- |
| Lines 1–8, excluding 6.27 | −3 to +1 (8 signs) | +2 to +16 (5 signs) |
| Lines 9–14 | −4 to 0 (5 signs) | +4 to +17 (4 signs) |
| Disputed 6.27 | −1 to 0 | |

This is an exploratory test. Whole-tile similarity gave conflicting
matches. We chose the two strips using the opening eight lines, then
tested the same measurements on lines 9–14. The marks at 6.27 are
unusually heavy. The lower edge survives and the plural fits the amount.

## Limits on the preceding line

The small diamond in *baiues* at 5.10 lacks the tall stroke visible at
3.30 in *Ségur* and 4.17 in *Calignon*. The [Bremen receipt](../f209r/README.md#calignon-and-the-german-journey)
supports the transport of jewels. Reading *bagues* still requires an
emendation. The two z shapes at 5.26–27 could represent 22, but no
second occurrence establishes a verb or tense. See the [code comparison](../f161r/README.md#two-unresolved-groups).
The amount is what Hautefort reported. The receipt does not verify it.
