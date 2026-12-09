# SUBMIT RESUME — u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4

Build finished 9 Dec 2026 ~09:55 WIB. NOT submitted. Submit by 22:00 WIB
9 Dec at the latest (entries close 10 Dec 2026 00:00 WIB).

## Repo

- URL: https://github.com/hadhi2004xx/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4
- Branch: `main`, public.
- Local HEAD (Pass 3): `2523281850f31888569bd701613976d1f6cef505`
  (Pass 4 adds this file; use the HEAD sha after the Pass 4 commit below.
  Remote HEAD must equal local HEAD after replay; verify before submit.)
- Passes (one commit each): Pass 1 draft call, Pass 2 sharpen to UTC,
  Pass 3 revise entrypoint (named level constants + gate self-check),
  Pass 4 verify + this resume.
- `.makefun/owner.json` wallet: `Hent2ShEVMHgVP924NfqYrmCaCBKLfEDkBmFdjx2vm3H`

## Kit

- Kit dir: `kit-fresh/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4-kit/`
- Tarball sha256: `300b0d84666542f9f0c0ba2af815211d43fd47ae2aef3babbe2734372af6ed44`
  (matches FASE0.md; NOT re-downloaded)
- Drift check: every file in `kit.json` verified against its sha256 —
  all OK, no drift.
- `bundle_sha256` in kit.json:
  `af8c6b263ce7ca7ae6f70fe03de4b19083cfd9827459b2e8d9a07dda56b16567`

## The call (exact)

> Long ETH tomorrow: a UTC daily close above $3,500 confirms the breakout toward $3,800. Wrong on a UTC daily close below $3,300.

- Chars: 127, bytes: 127, sentences: 2, UTF-8, no trailing newline.
- Direction: long. Catalyst: UTC daily close above $3,500 (breakout).
  Invalidation: one exact price, UTC daily close below $3,300. Target: $3,800.
- Level-based by design: no live ETH quote is available to this VM and the
  kit ships no price data, so no current price, news event or flow number
  is invented. All three elements are checkable after the fact.

## Determinism proof

Ran `python3 main.py` twice; both `/output/entry.txt` outputs sha256
`fb5e0947bed7851a43dd8e872107d3c31fab2389539a1ae7d0052f6d86e01739`
— byte-identical. Gate check: 1-240 chars ok, UTF-8 ok, 2 sentences.

## qa_gate

`~/workspace/tools/qa_gate.sh <project dir>` → **PASS** (1 warning: ArgZ
payout pin NOT registered on this account — prizes pay the account wallet
per owner decision 23 Nov 2026; pin registration stays an owner action).

## Notes for the submit agent

- Python on this VM is 3.12.3 (no 3.13 installed). `main.py` is stdlib-only
  and uses nothing version-specific; the grader runs its own Python.
- Node for kit commands: `/home/hatch/workspace/ubh/tools/node22/bin/node`
  (never system node).
- This contest is escrowed → submit with
  `--keypair /home/hatch/workspace/makefun/makefun-keypair.json`.
- Submit title MUST NOT contain a `$` character (a `$120` title got
  shell-mangled to `20` on the SOL submit). Use: `ETH tomorrow sharp call`.
- Transcripts: this build ran in a subagent session. The top-level agent
  attaches its own muse-usage rows plus the subagent's, then bundles.
  Prompt file for `--prompt-file` is the ubh-daily-cycle scheduled task
  body (supplied by the top-level agent); origin `scheduled`.
- WARNING (from the 9 Dec 09:27 WIB Milo submit): a submit agent was
  blocked by a system security notice on a kit directory listing. If the
  submit step hits the same notice, STOP, do not retry by another route,
  and report it as a blocker.

## Commands (run from the kit dir)

```sh
KIT=/home/hatch/workspace/ubh/projects/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4/kit-fresh/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4-kit
NODE=/home/hatch/workspace/ubh/tools/node22/bin/node
REPO=https://github.com/hadhi2004xx/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4
SHA=<local HEAD sha after Pass 4 commit>
cd "$KIT"

# 1. Bundle transcripts (top-level agent; --muse-usage rows attached first)
$NODE cli/makefun.mjs bundle --repo /home/hatch/workspace/ubh/projects/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4 \
  --out transcripts.tar.gz --muse-usage <usage-file> \
  --prompt-file <prompt-file> --prompt-origin scheduled --prompt-via "cron ubh-daily-cycle" \
  --mcp none --provider ipnext --model muse-spark-1.3 --instructions none

# 2. Pre-submit check
$NODE cli/makefun.mjs check --kit . --repo "$REPO" --transcripts transcripts.tar.gz

# 3. Submit (escrow contest: --keypair required; title has no $)
$NODE cli/makefun.mjs submit --competition u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4 \
  --repo-url "$REPO" --commit "$SHA" \
  --title "ETH tomorrow sharp call" \
  --keypair /home/hatch/workspace/makefun/makefun-keypair.json \
  --bundle transcripts.tar.gz \
  --prompt-file <prompt-file> --prompt-origin scheduled --prompt-via "cron ubh-daily-cycle" \
  --mcp none --provider ipnext --model muse-spark-1.3 --instructions none

# 4. Poll status until all server checks pass
$NODE cli/makefun.mjs status u-hamsyh-eth-tomorrow-sharpest-price-call-wins-0dd87ac4
```

Payout wallet: `Hent2ShEVMHgVP924NfqYrmCaCBKLfEDkBmFdjx2vm3H`.
