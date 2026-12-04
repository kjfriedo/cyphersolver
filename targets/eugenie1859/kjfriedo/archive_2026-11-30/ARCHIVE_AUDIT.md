# Prince Napoléon correspondence: archival source audit, 30 November 2026

This is a source-identification and verification addendum by Jozef Krajčovič,
prepared with ChatGPT and checked against manuscript images. It concerns the
Prince correspondence contributed under `kjfriedo/`. George Lasry's separate
Emperor–Empress reconstruction, its attribution, reported counts and reading
status are unchanged. No new ciphertext-only solution or complete new reading
is claimed.

Repository baseline: `92c55ee370049ce64c0cdf2609ffacbfe4678926`.

## What the repository held

The parent target presents Lasry's Emperor–Empress code. The Prince material is
a separate sibling contribution: 215 numeric groups from f7r, f10r, f11r and
f12r, received in issue #194 and preserved with a recorded SHA-256. Its values
were explicitly labelled word-model anchors or soft hypotheses. They were not
a transcribed contemporary key. The provenance note accurately described the
3 November import as not checked against the Gallica images.

The new comparison uses glossed witnesses in Archives nationales 400AP/144.
It does not retrospectively claim that a new check of the BnF images was made.
The original contributed TSV is retained byte for byte.

## Counterparts established by numeric comparison

| Contributed stream | Archives nationales witness | Numeric agreement | Qualification |
|---|---|---:|---|
| f10r | 400AP/144, vue 184/503 | 9/9 | Same two numeric blocks, including the spelling fragments of Florence. |
| f11r, ancien | 400AP/144, vue 181/503 | 31/31 | The overwritten/ambiguous stroke in 1749 remains uncertain; sequence agreement does not independently resolve it. |
| f11r, nouveau | 400AP/144, vue 181/503 | 26/27 | Contributed ordinal 55 is 1162; the AN running line has 2162 and a separate marginal annotation 1162 = tard. |

The corresponding AN message on vue 181 is dated **4 June 1859** and records
Alessandria to Florence. It explicitly labels both `Ancien chiffre` and
`Nouveau chiffre`. The long sequence agreement identifies a counterpart to the
contributed f11r numeric stream; it does not establish which physical copy came
first or when the glosses were added.

The 11 June message concerning d'Autemarre, Plaisance and Lodi is instead
present on **vue 186**. It is a different message. The earlier use of that
message as a whole-word witness for the f11r double-key stream therefore cannot
support the old model anchors. An edition may still be useful, but it must be
matched to the correct numeric document first.

The single 1162/2162 difference must remain visible. The marginal correction
may explain why the BnF transcription has 1162, but that is an interpretation,
not a demonstrated copying history. Neither numeral is silently substituted
for the other in the evidence tables.

## Model anchors contradicted by the matching manuscript glosses

| Scope | Code | Original model value | Direct gloss on AN vue 181 |
|---|---:|---|---|
| f11r counterpart, ancien | 616 | à | par, at both occurrences |
| f11r counterpart, nouveau | 1299 | division | puis |
| f11r counterpart, nouveau | 2041 | est | par |
| f11r counterpart, nouveau | 1308 | à | par |

These are corrections for the matching witness and key variant. **They do not
automatically set the values of the same numbers in f7r or f12r.** Conversely,
the old model anchors must not be retained as hard constraints for f11r or
propagated from that mistaken plaintext association to another letter.

Other directly legible nouveau glosses include 2079 = Division and
2218 = d'Autemarre. The separate margin gives 1162 = tard; it does not support
1162 = venir for this source. The prior soft proposal that ancien 2774 is a
null also needs renewed inspection: the AN copy carries spelling annotations
under its occurrences. No null-deletion rule is introduced here.

This audit records selected source glosses, not an exhaustive or globally
validated nomenclator. In particular, it does not infer the complete relation
between old and new keys from one aligned telegram or assert a key-rollover
date for every correspondent.

## Plaisance and Florence are distinguishable in a direct source

On vue 184, the first numeric block is **2157 1327**, with glosses for
à Plaisance. The second is **612 796 1293 114 1818 1828 541**: a numeral for two,
followed by glosses for mille, français, à and the fragments fl / or / ence.
All nine numbers agree with the contributed f10r stream, including **1828**.

Thus 1327 is directly glossed **Plaisance**, while Florence is represented by
three other groups in this message. Vues 185 and 186 independently repeat
1327 = Plaisance. These three witnesses are strong primary support for that
value in their contexts, but do not prove the value of f12r's 1327 without a
same-key comparison. They also do not by themselves resolve 2179, 298, or the
alternative proposed representations 543/431 and 449/583 in another context.

Vue 186 also glosses 2218 as d'Autemarre and 461 as Lodi. Vue 196 is another
numeric telegram with glosses, including 467 = Mantoue. Its message is dated
Volta, 29 June evening; the Parma form records receipt on 30 June. These dates
must not be collapsed into a single unqualified document date.

## The Tuscany plaintext passage: a new manuscript witness

AN **400AP/118, vues 511–518/624**, preserves a manuscript copy of the Prince's
letter to Commander Bon-Compagni, Florence, **9 June 1859**. The heading and
addressee are on vue 511; the ending and copy-conformity wording are on vue 518.
This audit does not identify it as the autograph sent original.

The passage beginning **“Est-ce pour un pareil résultat…”** crosses vues
513–514. The ensuing sentence begins **“Le matériel n'est pas en meilleur
état…”**. It discusses the strength and equipment of the Tuscan army, two
brigades, artillery, cavalry and the resources required for the campaign.

This supplies an archival witness to the external plaintext candidate already
used in the Prince project. It is not proof that the complete Bon-Compagni
letter is the plaintext of f12r, nor does it validate the proposed 19-group
window. A future exact-cover or alignment test must use a diplomatic transcript
of this copy, record variants against the printed edition, and validate all
repeated cipher groups. No f12r decipherment is claimed here.

## Other relevant archive leads

The complete official EAD inventory FRAN_IR_053754 contains image links for
63 of the 64 shelfmarks 400AP/106–169: all except 400AP/150. That is a statement
about catalogue links, not completeness of the physical units or an inspection
of every image. The following are useful routes beyond this comparison:

| Shelfmark | Material relevant to this project | Status |
|---|---|---|
| 400AP/117 | V Corps staff journal, order register, Ferri Pisani campaign diaries, 1859 | Gallery opened, 288 images. |
| 400AP/118 | Campaign reports, outgoing drafts and received letters, 1859 | Gallery opened, 624 images; Bon-Compagni copy located. |
| 400AP/126 | Broader alphabetical file containing Eugénie's letters, 1854–1890 | Gallery opened, 660 images for the whole file; no particular ciphered Eugénie letter identified in this audit. |
| 400AP/144 | Emperor's correspondence with his cousin; Nigra and other material | Gallery opened, 503 images; the glossed June telegrams above are here. |
| 400AP/148 | Prince's letters/drafts and reports to the Emperor | Image-linked catalogue descriptions; no additional specific counterpart identified here. |
| 400AP/150 | Italian memorandum, 27 March 1859; defence note, 1 May; campaign diary extract sent to the Emperor, 11 July | No image link found in EAD or detail page; request reproductions if needed. |
| 400AP/169 | Prince's code/nomenclator books, catalogued 1862–1888 | Cipher section has 346 images; use in 1859 not established. |

The Prince is Napoléon-Joseph-Charles-Paul Bonaparte (1822–1891), the Emperor's
cousin, not the Emperor's son, the Prince impérial. Later keys and different
correspondence branches must remain separately scoped. This file is sibling
context, not an additional solved system inside the Emperor–Empress entry.

## Reproducibility and files

- `sources.json`: precise archive locators, dates, image URLs and SHA-256 of
  the downloaded official `medium.jpg` bytes; the files are not guaranteed
  highest-resolution masters. Images themselves are not committed.
- `an400ap144_tokens.tsv`: separate numeric transcriptions of the two AN vue
  181 key variants and vue 184; no inferred full plaintext.
- `source_glosses.tsv`: selected directly legible glosses, scoped by witness,
  key variant and body/margin location; these are evidence rows, not a merged key.
- `compare_archive_witnesses.py`: standard-library comparison against the
  immutable 215-group contribution; original hash, counts and source variant
  are checked, and model-anchor conflicts are reported.
- `archive_comparison.json`: output of the command below.

```sh
python targets/eugenie1859/kjfriedo/archive_2026-11-30/compare_archive_witnesses.py --write
```

The unresolved f12r count remains **135 contributed groups against the reported
header 133**. Neither that count nor the f7r/f12r numerical readings is repaired
by the counterpart comparison. The main Emperor–Empress profile keeps its prior
method, attribution and scores. No DECODE update is sent or queued: the existing
target notes report no corresponding DECODE record, and this audit identifies
none.

## Primary links

- [Official EAD inventory export](https://www.siv.archives-nationales.culture.gouv.fr/siv/rechercheconsultation/consultation/ir/exportXML.action?irId=FRAN_IR_053754)
- [400AP/144 catalogue](https://www.siv.archives-nationales.culture.gouv.fr/siv/UD/FRAN_IR_053754/cswxs4gesm--1mjjwsv3bpj1i)
- [Vue 181: old/new-key parallel](https://www.siv.archives-nationales.culture.gouv.fr/mm/media/download/DAFANCH97_MIC032003596-medium.jpg)
- [Vue 184: f10r counterpart](https://www.siv.archives-nationales.culture.gouv.fr/mm/media/download/DAFANCH97_MIC032003599-medium.jpg)
- [Vue 185: Plaisance](https://www.siv.archives-nationales.culture.gouv.fr/mm/media/download/DAFANCH97_MIC032003600-medium.jpg)
- [Vue 186: 11 June telegram](https://www.siv.archives-nationales.culture.gouv.fr/mm/media/download/DAFANCH97_MIC032003601-medium.jpg)
- [Vue 196: Volta/Parma telegram](https://www.siv.archives-nationales.culture.gouv.fr/mm/media/download/DAFANCH97_MIC032003611-medium.jpg)
- [400AP/118 catalogue](https://www.siv.archives-nationales.culture.gouv.fr/siv/UD/FRAN_IR_053754/cswxs4djee--1elmrmk2ojsyl)
- [Vue 511: Bon-Compagni heading](https://www.siv.archives-nationales.culture.gouv.fr/mm/media/download/DAFANCH97_MIC027000801-medium.jpg)
- [Vue 513](https://www.siv.archives-nationales.culture.gouv.fr/mm/media/download/DAFANCH97_MIC027000803-medium.jpg) · [vue 514](https://www.siv.archives-nationales.culture.gouv.fr/mm/media/download/DAFANCH97_MIC027000804-medium.jpg)
- [Vue 518: end of copy](https://www.siv.archives-nationales.culture.gouv.fr/mm/media/download/DAFANCH97_MIC027000808-medium.jpg)

New tables, script and annotations: CC BY 4.0, Jozef Krajčovič, 2026.
