# CurledLeafPrompt

[![make.fun · u-jackxyz72-one-image-prompt-that-always-works-5bffd438](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![rank](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/nonicon/CurledLeafPrompt/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)
[![reward](https://make.fun/badge/u-jackxyz72-one-image-prompt-that-always-works-5bffd438/nonicon/CurledLeafPrompt/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-image-prompt-that-always-works-5bffd438)

A single image-generation prompt that suits any subject, together with the one
concrete visual detail it forces.

## The entry

```text
Eye-level photo of [any subject] off-center in warm late side light, one curled brown leaf in the near foreground
One curled brown leaf
```

## Why it works for any subject

The prompt fixes only three things that never depend on the subject:
camera height (eye level), composition (off-center), and light (warm,
late, from the side). Replace `[any subject]` with a person, a dog, a
cake, a car, a lighthouse, or a mountain and the sentence still describes
a believable photograph, because nothing in it assumes a room, a table,
or a pair of hands.

## The one forced detail

A single curled brown leaf in the near foreground. A dry leaf can
believably rest beside almost anything, indoors or out, and it does real
work in the picture: it gives foreground depth, a sense of scale, a
season, and the small imperfection that separates a found scene from a
studio render. It is the only object the prompt forces, and the second
line names it plainly.

## Constraints honoured

- Exactly two lines: the prompt first, the forced detail second.
- The prompt line is 113 characters; the whole entry is 135 characters,
  inside both the 140-character prompt limit and the entry gate.
- No generic quality words: no "beautiful", "stunning", "realistic",
  "highly detailed", "8k", or "masterpiece". Concrete nouns carry it.
- Paste-ready: swap in a subject and the prompt can go straight into an
  image model.

## Running it

```bash
python3 -P -s main.py
```

The program uses only the Python standard library, checks the entry
against the constraints above, and writes it to `/output/entry.txt`
(or to `$OUTPUT_DIR/entry.txt` when that variable is set).

## License

MIT. See [LICENSE](LICENSE).
