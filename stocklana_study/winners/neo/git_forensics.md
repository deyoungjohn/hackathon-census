# Git Forensics — Neo

**No public repository was submitted.** The platform's `github_url` field is `null`, and no repo is linked from the project page or the technical video.

## What can be verified

| Signal | Result |
|---|---|
| GitHub URL on submission | `null` |
| Repo clone | Not possible |
| Commit history / pre-existing code | Unknown |
| On-chain program IDs in submission | None published |
| Demo | https://neo.blueshift.gg/ — HTTP 200 (client-rendered shell) |
| Pitch video | Loom, 7.2s, **no audio track** |
| Technical video | Loom, 5:25, transcript available |
| Builder | @l0ste (`2uESnwhDVSPDZCBhegfUxjRNs5vxLh243QpyMGPmda88`) |

## Technical claims from the video

The founder (Leo, BlueShift) describes:
- a self-custody app that "behaves like a bank account";
- all key material and settings on-chain;
- a passkey hot-wallet keeper plus an email signer, a backup signer, and a cold-storage path;
- sponsored Solana gas (no fee payer for users);
- ~400 ms indexing and automated USDC index-fund rebalancing without keeper custody.

None of these claims can be checked at the code level because the code was not submitted. The 5:25 technical walkthrough is the only deep evidence.

## Forensic note

A 3rd-place, $15,000 winner with no public code is a major survivorship-bias data point: the judging rewarded the demo/video and product narrative, not inspectable on-chain artifacts. This is the opposite of the "working end-to-end demo" emphasis in the hackathon brief.

## Raw log

Not available.

## On-chain verification (RPC, 2026-10-23)

No program IDs, token mints, or transaction signatures are published. The demo at `https://neo.blueshift.gg/` returns HTTP 200 but is a client-rendered shell. No on-chain claim can be independently verified.
