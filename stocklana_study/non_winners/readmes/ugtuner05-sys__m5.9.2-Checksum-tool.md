# m59-checksum

Checksum verification and correction for Bosch Motronic **M5.9 / M5.9.2** 256 KB images,
plus the tools used to work the format out.

Nothing here is guessed. Every claim below was derived from a controlled
before/after pair — a stock image and the same image edited and corrected by a
known-good tool — and is reproducible from the scripts in this repo.

---

## The checksum block

Three big-endian words at `0xBF00`, followed by the part number in ASCII at `0xBF06`:

| Offset | Meaning | Status |
|---|---|---|
| `0xBF00` | total | = `0xBF02` + `0xBF04` |
| `0xBF02` | code | region **not yet identified** |
| `0xBF04` | calibration | **plain byte sum of `0x6800`–`0xBEFF`**, no init value |

The three words are **not independent**. `0xBF04 = 0xBF00 − 0xBF02` on every
image tested, stock and tuned, across two software versions.

### How `0xBF04` was established

A stock AHA image (DAMOS401) was edited across the whole calibration — 1387
bytes, `0x06806`–`0x0BEF6` — and corrected in WinOLS:

```
sum of (new - old) over the edited bytes    D178
change in the word at 0xBF00                D178
change in the word at 0xBF02                0000
change in the word at 0xBF04                D178
```

So `0xBF00` and `0xBF04` cover every edited byte at weight 1 — a plain byte
sum — and `0xBF02`'s region excludes the calibration entirely. The range then
matches exactly on **both** halves of the pair:

```
word at 0xBF04 == sum(bytes 0x6800 .. 0xBEFF) & 0xFFFF
```

### What is still unknown

`0xBF02`. It is a sum over the low area *below* the calibration, not over the
code above `0xC000`, but with small regions excluded:

```
AHA: word 3E30, sum(0x0200-0x67FF) = 3E5F   off by 0x2F
AEB: word 6452, sum(0x2020-0x67FF) = 647C   off by 0x2A
```

Two files of different software versions are not enough to pin the holes. See
[Contributing](#contributing).

---

## Tools

### `m59_checksum.py`

```
python m59_checksum.py check file.bin
python m59_checksum.py fix   tuned.bin out.bin
python m59_checksum.py fix   tuned.bin out.bin --reference stock.bin
```

Verifies or corrects a 256 KB M5.9 image.

**For calibration-only changes — maps, which is what most tuning is — the
correction is complete and exact.** The code word is untouched by map edits, so
it never needs to be known.

With `--reference` the tool diffs against the stock image and **refuses to
write** if anything outside the calibration changed, rather than producing a
file with a wrong code word.

### `make_probes.py` / `analyse_probes.py`

```
python make_probes.py    stock.bin probes/
python analyse_probes.py stock.bin probes/ corrected/
```

`make_probes` writes one image per probe offset, each differing from the input
by a **single byte**. Correct them all in a known-good tool, then
`analyse_probes` reports, for each offset, whether a given checksum word moved
— and therefore whether that byte lies inside its region. A second, narrower
round pins the boundaries exactly.

This is the method that produced the result above, and it is worth reusing on
any ECU whose checksum layout is unknown: each probe is an independent yes/no
answer about one offset, and it needs no knowledge of the processor.

---

## Two findings worth repeating

**WinOLS does not correct the word at `0xBF02`.** Twenty-two single-byte probes
spread from `0x00300` to `0x27000`, every one corrected in WinOLS: that word
never moved, including for probes at `0xC000`, `0x18000` and `0x27000`, in the
middle of the code. For map tuning this doesn't matter. **If you patch code,
nothing is correcting that word for you.**

**Don't brute-force these ranges from a single file.** Searching 8 million
candidate regions for one whose sum matches a stored word returns roughly 400
hits per target — precisely the chance rate for a 16-bit sum. A single-file
match is almost certainly a coincidence. Two or three known-good images of the
same software version make a match mean something; four make it proof.

---

## Contributing

Two things would finish this off:

1. **Stock, checksum-correct dumps of the same software version.** A wrong
   range survives one image at 1 in 65536; four images at 1 in 2^64. Post or
   PR them and the remaining region falls out.
2. **The main processor part number from an M5.9 board.** It is not a C167 —
   zero `RETS` instructions in 96 KB of code. With the instruction set known,
   the checksum routine can be read straight out of the firmware and the
   guesswork ends.

---

## Credit

The structure of the problem, and the published starting point for the M3.x /
M5.x range list, came from ecuprog7's thread on NefMoto. The before/after image
pair that made the calibration range provable was produced specifically for
this work.

## Warning

Flashing an image with wrong checksums can leave an ECU that will not start.
Verify with a second tool before writing to hardware, and keep a known-good
dump. This software comes with no warranty of any kind.

## License

MIT
