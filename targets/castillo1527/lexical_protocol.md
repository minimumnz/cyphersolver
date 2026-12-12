# Castillo 4375 · Prospective lexical check, 13 December 2026

The four proposals are already known. This fixes the new sources, scoring
and controls before inspecting their word lists. It tests completion of
a missing letter given word boundaries and the other letters. It cannot
authenticate a sign, a date, a weight or the chosen word boundaries.

Use exactly the train, dev and test CoNLL-U files for both Spanish
treebanks below. No supplementary vocabulary. Report separately and pooled.

* UniversalDependencies/UD_Spanish-AnCora at 42b0cec031d661d411bb905cbaf3e508b0dfbf5b
* UniversalDependencies/UD_Spanish-GSD at de16cd88598b302a9a5dab502e10d667458072f7

Within each sentence use FORM from integer rows in order. Ignore range
and decimal rows. Lowercase, decompose Unicode, remove combining marks,
map v to u and y to i as in replay. Only a-z words qualify. Others
break adjacency. Include names and repeated tokens. Count all occurrences,
without a frequency cutoff. Report all distinct normalized answers.

Test the masks supplied by context_check.py at b94a245ef for 62, 74,
193, 460. Expected normalized answers are cinco, con, toneladas, poblo.
For each, search (1) single words and (2) the same words immediately
followed by the next accepted word if contiguous in the cipher (de
and harto respectively at 62 and 74, otherwise inapplicable). Do not
bridge clear words or marks. The two searches are separate.

Controls use every accepted word of at least three letters, masking
each letter in turn. Report all such trials and separately initial
letters. For adjacency require a contiguous accepted successor.
Count zero answers, multiple answers, unique correct and unique wrong.
Repeated spans count separately. Report miscalls. A unique match is
support only if the pooled list gives just the prediction and each
treebank yields it independently. If any unique errors occur in the
corresponding all-position control, explicitly flag that method as
fallible. Keep all words probable pending review regardless of result.
The samples are modern and their vocabularies overlap.
