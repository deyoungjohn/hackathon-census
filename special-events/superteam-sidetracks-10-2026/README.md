# Superteam side tracks — held side event, October–November 2026

Twenty-nine Superteam Earn listings whose winners were announced by 27 November 2026, with 194 awarded submissions. Twenty-seven are Colosseum Crypto World's Fair regional or sponsor side tracks, and two are the Blockchain Hack Kraków and Warsaw submission bounties. They were imported into the main census on 27 November and moved out on 28 November by user instruction: "remove them from the main census and track them as side events. We wait for the main Colosseum result."

They are not census data while held. `discovery_recheck_2026_11_28.jsonl` in the main package records each listing as `deferred`, to be rechecked after Colosseum's Crypto World's Fair main results and then admitted only on a user decision.

| File | What it is |
|---|---|
| `sidetracks_units_and_winners.json` | The 29 units and 194 records exactly as they stood in the census on 27 November (49 and 30 canonical fields) |
| `superteam_cwf_sidetracks_additions_2026_11_27.json`, `apply_superteam_cwf_sidetracks_2026_11_27.py` | The original payload and apply script. Running the script from the package folder re-adds the units to the main census, so do this only on user instruction |
| `sidetracks_dossiers.jsonl`, `sidetracks_gaps.jsonl` | Their deep-review dossiers and open evidence gaps |
| `sidetracks_repository_evidence.json` | Award-time code reads of their repositories (114 read at the deadline commit; 47 private or removed) |

How the records were built (main strategy §45):
- Rosters, positions and entry counts come from Superteam's public listing API.
- Names, repositories and team sizes come from Colosseum's project directory, read in the user's signed-in session. Some names come from public page or video titles, and every record says which source it used.
- No launch-network check was made, no video was viewed and no payout was verified.
