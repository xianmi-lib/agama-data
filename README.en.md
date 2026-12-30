# agama-data — Zhuang Chunjiang's Agama & Pāli Parallel Corpus (Public Archive Snapshot)

**Language / 語言**: [繁體中文](README.md) | English

`agama-data` is a versioned, UTF-8 structured public archival snapshot of **Upasaka Zhuang Chunjiang's** (莊春江居士, d. August 2025) lifelong Chinese-Pāli Agama and Nikāya parallel reading corpus from [agama.buddhason.org](https://agama.buddhason.org/), rescued verbatim on 2026-12-30 by [Xianmi Library](https://www.xianmi.co/) and released under the original **CC BY-NC-SA 4.0** license for Buddhist studies, digital humanities, and long-term multi-copy preservation.

- **Online Reading Edition (non-commercial, permanently ad-free)**: [Traditional Chinese (Original)](https://www.xianmi.co/zh-tw/agama/) | [Simplified Chinese](https://www.xianmi.co/agama/)
- **Original Book PDFs**: Attached to the corresponding [GitHub Release](https://github.com/xianmi-lib/agama-data/releases) with `PDF-SHA256SUMS.txt`.

## Contents (`v1.0.0`, archived 2026-12-30)

- **`data/manifest.json`**: Corpus-level counts, 24 canon summaries, 7 book registries (with release PDF SHA-256 digests), 5 Taishō merged-sutta redirect mappings, and the original workshop mission statements.
- **`data/suttas/*.jsonl`** (24 JSONL files, **7,348 suttas** total, one JSON object per line):
  - **Chinese Agamas with North-South Parallels (2,082)**: `sa` (1,357), `ma` (222), `da` (30), `aa` (473).
  - **Pāli Nikāyas & Minor Collections (3,948)**: `sn` (1,806), `mn` (152), `dn` (34), `an` (1,764), `ud` (80), `it` (112).
  - **Khuddaka Nikāya & Milindapañha (1,318)**: `kh` (9), `dh` (26), `su` (73, including rescued `su/48` previously orphaned by a `Su.js` typo), `vi` (85), `pv` (51), `th` (112), `ti` (73), `ap` (603), `bv` (29), `cp` (35), `ps` (30), `ni` (39), `ja` (117, Zhuang's 2023–2025 final translations), and `mi` (36).
  - Every sutta record preserves Zhuang's verbatim Traditional Chinese text, parallel layers (`agama_html`, `nikaya_html`, `pali_html`), comparative annotations (`comp_notes`), glossary note IDs (`glossary_note_ids`), static cross-references (`cross_refs`), and cryptographic provenance (`source.raw_sha256`).
- **`data/glossary-notes.json`**: **999** shared Agama terminology notes (covering 215,902 in-text invocations with zero missing targets).
- **`data/topics.json`**: Seven-category thematic indexes for `SA`, `MA`, `DA`, and `AA` (**1,165 topics**).
- **`data/books/*.json`** & **`assets/book-img/`**: **7** original books (**279** UTF-8 chapters; 54 legacy Big5 chapters cleanly decoded) plus **15** original book illustrations (`964 KB`).
- **`data/study-and-misc.json`**: 4 Pali self-study lessons, Daily Reflection (`anf`), and the `SA` structural guide (`SA/S.htm`).
- **`schemas/*.schema.json`**: 6 Draft 2020-12 JSON Schemas validating every JSON and JSONL record offline.

## Third-Party Exclusions

All third-party materials hosted on `agama.buddhason.org` were strictly excluded to preserve clear CC BY-NC-SA 4.0 licensing: `/ccc/`, `/d.htm`, `/video/`, `book/aps/`, `/pa/`, and `study/dic.php`. See [NOTICE](NOTICE) for complete provenance and adaptation notes.

## Offline Verification

```bash
pip install "jsonschema>=4.19"
python3 scripts/validate.py
```

The validator checks `SHA256SUMS.txt`, `datapackage.json`, all 6 Draft 2020-12 JSON Schemas (including every one of the 7,348 JSONL records), cross-file referential integrity, third-party exclusion gates, and public boundary hygiene.

## License & Citation

Released under **Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)** — see [LICENSE](LICENSE), [NOTICE](NOTICE), and [CITATION.cff](CITATION.cff).
