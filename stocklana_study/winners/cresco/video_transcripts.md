# Video Transcripts — Cresco

All videos were retrieved/liveness-checked on 2026-10-23. Timestamps are from platform captions.

## Submission Video (listed as both Pitch and Technical): Cresco for Stocklana hackathon Pitch video

- URL: https://youtu.be/e8qMwzTrU4M
- Channel: Ukachi Benita
- Uploaded: 2026-09-25T12:27:43-07:00
- Duration: 1:12 (72s)
- Transcript: auto-generated captions (English)

### Transcript

[00:00] Most young people enter into investing
[00:02] with two bad choices. Either they only
[00:04] practice theory or they jump right
[00:06] straight into real market without
[00:08] understanding what they are doing.
[00:09] Cresio is a financial learning and
[00:11] investing app for young people powered
[00:14] by Solana. They learn with real market
[00:16] data, practice investing safely, and
[00:19] eventually graduate into parent
[00:21] supervised real investing. The child
[00:23] under their parent's supervision can set
[00:25] up an account. The parent defines the
[00:27] boundaries of which the child can
[00:29] invest. Inside those limits, the child
[00:31] can act independently. And if they want
[00:33] to go beyond the limits your parents
[00:35] set, they can ask for more room.
[00:37] Practice mode happens on Solana devnet
[00:39] where children can learn using real
[00:41] on-chain actions without financial risk.
[00:43] Cresio money mode is designed for Solana
[00:46] mainnet where parents control limits can
[00:48] govern real tokenized stock invested.
[00:51] And Solana is the perfect place to build
[00:52] this now. Tokenized stocks are coming on
[00:54] chain and the right infrastructure like
[00:56] Pyth which provide real market data to
[00:59] build experience around. Cresio takes
[01:01] real on-chain primitives and turns it
[01:03] into something a young person can
[01:05] actually understand, practice with, and
[01:07] safely eventually use with real money
[01:09] under their parent's supervision.

## Technical Demo (linked from README): CRESCO Technical Demo: Solana Stocklana 2026 | Onchain Financial Boundaries

- URL: https://youtu.be/hMjQcjsd-Ws
- Channel: Faadil Boussari
- Uploaded: 2026-09-25T22:26:44-07:00
- Duration: 4:42 (282s)
- Transcript: auto-generated captions (English)

**Description (verbatim):**

```
CRESCO explores progressive financial agency: giving young people the ability to learn and act independently inside explicit family-set financial boundaries.

This technical demo shows how CRESCO turns those boundaries into enforceable rules on Solana.
```


### Transcript

[00:01] Cresco, financial independence should
[00:03] not happen all at once.
[00:08] Kids usually get two options. Ask a
[00:10] parent every time or no real boundary at
[00:13] all. Cresco takes a third path. Act
[00:16] freely inside bounds. Ask only at the
[00:19] boundary.
[00:20] This is Cresco, the family web app built
[00:23] with Next.js. Learning progress is kept
[00:26] separate from the key.
[00:28] Lessons are source backed. Finishing one
[00:31] never changes the key.
[00:33] Fresh pith quotes are labeled live.
[00:36] Everything else is a labeled sample.
[00:39] ZAPLX
[00:40] is a token representation, not automatic
[00:43] shareholder title.
[00:44] Practice is virtual. Money mode moves a
[00:47] demo SPL token on Solana devnet. The key
[00:51] page shows the limits and only the
[00:54] boundary moments.
[00:56] The key is standing authority, not a per
[00:59] action approval key. Inside the key,
[01:01] allow with no approval.
[01:04] At the boundary, refuse and explain. The
[01:07] guardian can say, "Not this time, allow
[01:10] once, or widen the key." Learning and
[01:14] scores never widen authority.
[01:17] Here is the canonical flow on two phones
[01:19] at once. Alex, the child, and Sam, the
[01:22] guardian.
[01:24] Alex signs in with a child demo session
[01:26] and switches to money mode.
[01:28] His key, $10 per action, 50 per month,
[01:32] Apple only. Inside it, he acts alone.
[01:36] Step one, $5 an Apple inside the key.
[01:39] Allowed, no parent approval, and no
[01:42] request sent.
[01:44] The receipt shows the key version,
[01:46] decision, network, and proof.
[01:49] Step two, $12, above the $10 limit.
[01:52] Refused. Alex can adjust, practice, or
[01:55] ask.
[01:57] Step three, Alex asks for more room. His
[02:00] reason never goes on chain.
[02:02] Sam gets one request, not an approval
[02:05] queue.
[02:06] Three choices, not this time, allow
[02:08] once, or widen the key. Step four, allow
[02:12] once for exactly $12. Key version seven
[02:16] stays unchanged.
[02:18] Step five, Alex changes it to $11,
[02:21] refused. $12 was approved, not anything
[02:25] up to 12.
[02:27] Step six, back to the exact $12.
[02:30] Allowed, the permission is now used and
[02:33] the key is still version seven.
[02:35] Step seven, the same $12 again, refused.
[02:40] Once means once.
[02:42] The exception moved, the boundary did
[02:44] not.
[02:50] The web app talks to the Cresco app e on
[02:53] Cloudflare workers. Faith provides
[02:55] signed price evidence. It can stop an
[02:58] action, but never widen a key.
[03:00] Every money action goes through the
[03:02] Solana program before the token moves.
[03:04] The UI is not the guard, the capital
[03:07] path is.
[03:08] The rule lives in the Solana program
[03:10] that moves the demo capital, not in the
[03:12] UI.
[03:14] A used permission, a stale nonce, or the
[03:17] wrong request hash is refused before any
[03:20] transfer. The notional is recomputed
[03:23] from signed Pyth prices and must match
[03:26] the approval.
[03:28] The permission is consumed in the same
[03:30] instruction as the transfer.
[03:35] The durable object mirrors the exact
[03:38] action check and deduplicates with item
[03:40] potency keys.
[03:44] This exact sequence ran on Solana devnet
[03:47] in CI with real signatures.
[03:51] $11 refused, 12 executed, key seven
[03:55] stays seven, replay refused. 87 back-end
[03:59] tests and 58 web tests pass, negative
[04:02] paths included.
[04:05] The phones earlier used a local replay
[04:07] of the API. These devnet transactions
[04:10] are real.
[04:13] Refusal and uncertainty are first-class
[04:15] outcomes. Allow, refuse, pending,
[04:19] unknown.
[04:20] >> And real failures stay in the record
[04:22] instead of being hidden behind a
[04:24] prettier demo.
[04:27] >> Here is what is proven and what is not
[04:29] claimed.
[04:35] Solana makes financial assets
[04:36] programmable. Cresco makes authority
[04:39] over those assets programmable for
[04:41] humans.

## Post-hackathon World's Fair pitch (linked from README): Visit source

- URL: https://youtu.be/uBMRdPh6ggw
- Channel: 
- Uploaded: 
- Transcript: unavailable

**Transcript error:** VideoUnplayable: 
Could not retrieve a transcript for the video https://www.youtube.com/watch?v=uBMRdPh6ggw! This is most likely caused by:

The video is unplayable for the following reason: This video has been removed by the uploader

If you are sure that the described cause is not responsible for this error and that a transcript should be retrievable, please create an issue at https://github.com/jdepoix/youtube-transcript-api/issues. Please add which version of youtube_transcript_api you are using and provide the information needed to replicate the error. Also make sure that there are no open issues which already describe your problem!

## Post-hackathon World's Fair live demo (linked from README): CRESCO live demo: one exact exception on Solana Devnet | Product walkthrough

- URL: https://youtu.be/QeIzBfRx-bA
- Channel: Faadil Boussari
- Uploaded: 2026-10-12T21:59:39-07:00
- Duration: 2:22 (142s)
- Transcript: auto-generated captions (English)

**Description (verbatim):**

```
Product walkthrough of CRESCO on Solana Devnet: a live family mandate, an action inside the limit executed with no approval, an action above the limit refused by the program, and one exact exception approved once without widening the standing limit.

The video also shows pause and resume with the MandateNotActive refusal, and the Solana Explorer receipt of the approved exception (instruction ExecuteSwapOnceWithPyth, log CRESCO_ORCA_EXCEPTION_SWAP).

Submitted to the Colosseum Crypto World's Fair (October 2026). Devnet only, demo tokens.

Live product: https://cresco.faadil-casecraft.workers.dev
Live desk: https://cresco.faadil-casecraft.workers.dev/worlds-fair/desk
Code and receipts: https://github.com/Faadil1/cresco
Program (Solana Devnet): 7pgPuPZSUUtFcvFtVGmS3piCE1bHY35kjb14vct9v45Z
Receipt: https://explorer.solana.com/tx/5QH3cn1ReQTaK4bvSc2wiwmXhzi8jFKJkKzoLWNndJTbgNS1cSDTKMf8sU8B7FXazu5nHhc1ubAP7ZpYBe9otFE3?cluster=devnet
```


### Transcript

[00:00] Presco has two sitting family and
[00:03] delegated capital on one on core
[00:05] programs. I will run family on devnet
[00:08] with my own wallet as the guardian.
[00:12] Each person get a private link at tick
[00:16] wallet guardian. So my wallet not the
[00:19] server or the authority on chance.
[00:26] One wallet signs transaction, create the
[00:29] mandate, the access rule, and the votes
[00:32] in the Presco program.
[00:36] 30 cents is under the line. The chain
[00:40] add a loan on Orca Swap with the limit
[00:44] checked against the a bite price inside
[00:47] the program. No approval needed. 75
[00:52] cents is above the line. The program
[00:54] refuses and Presco turn it into one
[00:57] exact request amount minimum output
[01:01] price limit deadline.
[01:03] The parent approve with their own
[01:06] wallet. The one use allowance bound to
[01:09] that request executes once. The line is
[01:13] still 50 cents.
[01:16] A paused mandate is a hard stop. The
[01:20] program refuses with no exception but
[01:23] and resuming takes another wallet
[01:26] signing.
[01:42] Every step is a public devnet
[01:45] transaction with the Presco program ID
[01:48] in the assertion. And what certain
[01:52] results show as unknown, never as
[01:55] success.
[01:58] Delegated capital is the same program
[02:03] allocator strategy or AI agent risk
[02:06] owner. Agent had through our MCP server
[02:11] whose tools cannot approve or widen the
[02:15] only meat. Code and receipt are in the
[02:19] GitHub report. Thank you.
