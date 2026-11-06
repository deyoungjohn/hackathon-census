# BNB Hack Tokenized Stocks: execution vs ideation

29 October 2026 · Young John · exported from the Claude doc https://claude.ai/artifact/9eRhdBqByvPdFkospi6dbh

This is a separate field study. Its results are not part of the canonical census.

## Answer

The winners mostly won on execution. All five had verified BSC mainnet transactions from before the 11 October deadline; only 8 of 27 public non-winning entrants did. Winners also had a median of 38 test files against 6, and every winner shipped a live app and a demo video.

Ideas were not what set them apart. Two of the five winning ideas were also built by non-winners: SendStock tipped friends real stocks just as Moi gifted them, and Elitr built trading agents like 4lpha. In both pairs the winner was the stronger build.

Idea choice still mattered among the strongest builders. Five non-winners matched the winners on execution signals, but four of them sat in crowded or peripheral categories (11 entrants built fair-price scanners or safety gates) while the winners framed a clear user moment: a first stock, a gift, a trade while Wall Street is closed.

Confidence is moderate. A quarter of the score was the Developer Experience Report, which is not public, and the field here is only the 27 entrants who published a repository that identifies itself as a submission.

## The field

27 non-winning entrants were compared with the 5 winners. Submissions went through a private Google Form and the organizer published no gallery or submission count, so this is a public, self-identified sample, not the whole field.

Entrants were found through web searches for public GitHub repositories that name the hackathon, the tokenized-stocks theme or its required stack. Of 33 candidate repositories:

- 27 projects were kept. StockGap's agent and seller repositories count as one project.
- [Stock Token Verifier](https://github.com/BonyNode/bsc-stock-token-verifier) was dropped because it never claims to be a submission.
- [Weekend Gap Guard](https://github.com/NidSleep/weekend-gap-guard) and a second [Redeye](https://github.com/kamalbuilds/redeye) were dropped because they have no commits before the deadline.
- [Sunday Desk](https://github.com/Benito3262/sunday-desk) was dropped because its README says it is a personal build, not the team's submission (the same author's [Parity](https://github.com/Benito3262/Parity) is kept).
- [River](https://github.com/Izval/rivrwa) could not be cloned and was not analyzed.

## Winners and entrants side by side

Every winner has at least five mainnet transactions verified before the deadline; only six of 27 entrants reach four. Five entrants combine mainnet proof with 16 or more test files: Proof of Position, Elitr, StockGap, Praeva and Bitstock. Figures are measured at each repository's last default-branch commit before 11 October 12:00 UTC.

| Project | Result | Idea category | Commits by deadline | Source lines | Test files | Mainnet txs verified before deadline |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| [Moi](https://github.com/ramakrishnanhulk20/Moi) | 1st | Gifting & first-stock onboarding | 26 | 30,505 | 55 | 7 |
| [4lpha](https://github.com/4lphaAI/4lpha-marketplace) | 2nd + Agentic Wallet prize | Autonomous trading agents | 151 | 397,936 | 638 | 12 |
| [Redeye](https://github.com/Jennycruzy/redeye) | 3rd | After-hours / weekend gap | 140 | 28,769 | 38 | 12 |
| [TARE](https://github.com/0xkinno/tare) | 4th | Orders & automated buying | 20 | 12,500 | 13 | 12 |
| [Firstshare](https://github.com/Abdul-Jimoh/firstshare) | 5th + Agent Studio prize | Gifting & first-stock onboarding | 51 | 8,334 | 9 | 5 |
| [Proof of Position](https://github.com/officialhulk40-coder/proof-of-position) | Not placed | Social, memes & competitions | 98 | 15,671 | 71 | 12 |
| [Elitr](https://github.com/mrnetwork0001/Elitr) | Not placed | Autonomous trading agents | 116 | 19,713 | 16 | 12 |
| [StockGap](https://github.com/Alejdro83/stockgap-agent) | Not placed | Fair price & pre-trade safety | 54 | 13,848 | 21 | 9 |
| [Stockyard](https://github.com/Glayzz/stockyard) | Not placed | Social, memes & competitions | 66 | 6,315 | 0 | 7 |
| [Praeva](https://github.com/dyplux/bnb-tokenized-stocks-2026) | Not placed | Fair price & pre-trade safety | 366 | 10,836 | 25 | 4 |
| [NightDesk](https://github.com/PhiBao/nightdesk) | Not placed | Fair price & pre-trade safety | 20 | 3,522 | 4 | 4 |
| [Bitstock](https://github.com/usebitstock/bitstock) | Not placed | Fair price & pre-trade safety | 79 | 9,578 | 26 | 3 |
| [OmniBasket AI](https://github.com/EAZITECH1/omnibasket-ai) | Not placed | Orders & automated buying | 16 | 5,080 | 6 | 3 |
| [Yieldvest](https://github.com/mycyi1994-hash/NewBNBHACK) | Not placed | Orders & automated buying | 184 | 47,214 | 108 | 0 |
| [OneTicker](https://github.com/JemIIahh/oneticker) | Not placed | Fair price & pre-trade safety | 56 | 5,977 | 22 | 0 |
| [StockGrid AI](https://github.com/mualexx0/stockgrid-ai) | Not placed | Autonomous trading agents | 11 | 8,838 | 19 | 0 |
| [feast-agent](https://github.com/feastmeme/feast-agent) | Not placed | Social, memes & competitions | 14 | 4,707 | 19 | 0 |
| [Ghost Market](https://github.com/ErickAmestegui/ghost-market) | Not placed | After-hours / weekend gap | 43 | 12,040 | 16 | 0 |
| [Stockroom](https://github.com/adilhusain01/stockroom) | Not placed | Lending & DeFi primitives | 31 | 17,809 | 15 | 0 |
| [Assay](https://github.com/techbone/assay) | Not placed | Fair price & pre-trade safety | 36 | 5,045 | 12 | 0 |
| [Folio Lab](https://github.com/noobstar3310/bnb-hack) | Not placed | Orders & automated buying | 49 | 8,361 | 12 | 0 |
| [CircuitStock](https://github.com/jordiparis165/circuitstock-agent) | Not placed | Fair price & pre-trade safety | 36 | 6,964 | 6 | 0 |
| [BNB RWA Hub](https://github.com/cengizhantekin/bnb-rwa-hub) | Not placed | Research & analytics | 10 | 8,394 | 6 | 0 |
| [Promptfolio](https://github.com/ashfakcodes/promptfolio) | Not placed | Orders & automated buying | 12 | 7,022 | 4 | 0 |
| [Closing Bell Agent](https://github.com/daveaire/closing-bell-agent) | Not placed | Fair price & pre-trade safety | 12 | 954 | 2 | 0 |
| [SendStock](https://github.com/KAMEVETRICS/sendstock) | Not placed | Gifting & first-stock onboarding | 6 | 3,056 | 2 | 0 |
| [UPLOOP](https://github.com/howardfung7-prog/uploop-bnbhack) | Not placed | Social, memes & competitions | 1 | 12,353 | 2 | 0 |
| [Parity](https://github.com/Benito3262/Parity) | Not placed | Fair price & pre-trade safety | 14 | 2,392 | 1 | 0 |
| [Bystok](https://github.com/Lioniee/Bystok) | Not placed | Fair price & pre-trade safety | 19 | 2,737 | 0 | 0 |
| [PreFlight](https://github.com/holyaustin/preflight-tokenized-stocks) | Not placed | Fair price & pre-trade safety | 5 | 523 | 0 | 0 |
| [Bellproof](https://github.com/Adeyemir/bellproof) | Not placed | Autonomous trading agents | 21 | 1,409 | 0 | 0 |
| [SecStock](https://github.com/artomily/secstock) | Not placed | After-hours / weekend gap | 8 | 726 | 0 | 0 |

Mainnet transactions are those linked in the repository's Markdown files and found on BSC, capped at 12 checked per project. 4lpha's source-line count includes a pre-existing product, so it is not comparable with the others. UPLOOP's public repository is a one-commit cut of a private codebase.

## Idea overlap

No winning idea was unique, and the most popular idea won nothing outright. Eleven of 27 entrants built fair-price scanners or pre-trade safety gates; the two winners that touch that theme (TARE and Firstshare) wrapped it inside a user action, a standing order or a first purchase, instead of shipping it as a standalone screen.

| Idea category | Entrants | Winners | Where a winner met a close rival |
| --- | ---: | ---: | --- |
| Fair price & pre-trade safety | 11 | 0 | TARE and Firstshare use fair-price checks as a feature, not the product |
| Orders & automated buying | 4 | 1 | TARE (standing orders) vs Yieldvest, OmniBasket AI: Yieldvest had more code and tests but no mainnet proof |
| Social, memes & competitions | 4 | 0 | Proof of Position had winner-level execution and still placed nowhere |
| Autonomous trading agents | 3 | 1 | 4lpha vs Elitr: same idea, both mainnet-proven; 4lpha was a far larger, pre-existing product |
| After-hours / weekend gap | 2 | 1 | Redeye vs Ghost Market and SecStock: neither rival shows mainnet transactions |
| Gifting & first-stock onboarding | 1 | 2 | Moi vs SendStock: near-identical idea (send a friend a real stock); Moi had 26 commits, 55 test files and mainnet proof, SendStock 6 commits, 2 test files and none |
| Lending & DeFi primitives | 1 | 0 | — |
| Research & analytics | 1 | 0 | — |

The weekend-gap theme shows up in many more projects than its category count suggests: most fair-price and trading entrants open with the Friday-close problem too. Redeye won with it by acting on the gap and grading itself at the open, not just displaying it.

## The execution gap

Winners separate most clearly on proof that the product ran on mainnet and on test depth; mentioning the sponsor stack did not separate anyone.

| Signal (at the deadline commit) | Winners (5) | Entrants (27) |
| --- | --- | --- |
| Linked mainnet transactions verified before the deadline | 5 of 5 | 8 of 27 |
| Median test files | 38 | 6 |
| Median commits | 51 | 21 |
| Median source lines | 28,769 | 6,964 |
| Own Solidity contracts in the repository | 4 of 5 | 8 of 27 |
| Live app link in the README | 5 of 5 | 13 of 27 |
| Demo video linked in the README | 5 of 5 | 6 of 27 |
| Mentions Agentic Wallet or Wallet Skills | 5 of 5 | 23 of 27 |
| Mentions BNB Agent Studio | 3 of 5 | 18 of 27 |

The two special prizes followed depth, not mention: 4lpha (Agentic Wallet prize) runs hosted agents on users' Agentic Wallets, and Firstshare (Agent Studio prize) built a Studio checker agent that other agents pay through an on-chain escrow. Most entrants named the same tools in their README.

## Method and limits

Every repository was cloned as data and read at its last default-branch commit before 11 October 12:00 UTC; no project code was run and no wallet was connected. Transactions linked in Markdown files were looked up on BSC mainnet, and idea categories were assigned by hand from each README's opening description.

- **What judges saw that this does not:** the Developer Experience Report (25% of the score), demo videos and the deployed apps' behaviour. Only one video-or-app link per project was counted; none was watched.
- **Sample:** only entrants with a public, self-identified repository. Teams that kept code private or never published are missing, and UPLOOP's repository is only a partial public cut, so the true field is larger and probably weaker on average.
- **Signals are proxies:** commits, lines and test files measure effort and polish, not quality; the judging weights were technical implementation 30%, creativity 25%, the report 25% and product quality 20%.
- **Not part of the census:** these results are kept out of the canonical corpus, as requested.

Per-repository measurements are in `field_metrics_2026_10_29.json` in this folder.

Sources: [winners announcement](https://www.bnbchain.org/en/blog/meet-the-winners-of-bnb-hack-tokenized-stocks-edition-with-binance-web3-wallet), [hackathon rules](https://www.bnbchain.org/en/blog/bnb-hack-tokenized-stocks-edition-with-binance-web3-wallet), [hackathon page](https://www.bnbchain.org/en/hackathons/tokenized-stocks); project repositories are linked in the table above.
