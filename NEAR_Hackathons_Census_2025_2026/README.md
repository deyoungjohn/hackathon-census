# NEAR Hackathons Census2025–2026

Read Report.md first. Drop NEAR_Hackathons_Census_2025_2026.jsonl into a chatbot for the complete verified archive. hackathons.jsonl and projects.jsonl are the editable49/30field canonical files; awards.jsonl stores one row per award. Event/project IDs are reciprocal. Only qualifying2026NEARCON records also appear in the main census.

41rewarded software submissions are retained across3verified allocations. All30content submissions,30content awards and2content-only units have been removed. This is a verified-allocation archive plus discovery inventory, not a claim of globalNEARdiscovery saturation. Unknown dates and amounts remain null. input_software_leads.jsonl contains the six in-scope unverified source leads. The original attachment is preserved outside this released package. event_inventory.jsonl retains all six software-event leads and the related Agent Wars lead. pending_awards.jsonl and upcoming_event_details.json retain incomplete/future work.

build_workbook.mjs regenerates the separate workbook from JSONLs with @oai/artifact-tool. fetch_evidence.py and urls*.json recover public evidence online; raw pages are not shipped. check_repositories.py documents the bounded2026history check and requires fetched project responses. main_2026_import_payload.json is a reviewed upsert payload, not an instruction to overwrite an entire main corpus. Verify existing IDs before import, preserve relations, regenerate derived artifacts and run the main validator. No new fields or Notion databases were created for these records.

All source retrievals in source_receipts.json are dated20October2026. Report publication dates separately from retrieval and payment dates. Video URLs were extracted, not watched.


A NEAR-only compact corpus is available at `hackathon_winners_compact_corpus_NEAR_2026_10_26.md`, generated from `NEAR_Hackathons_Census_2026_10_26.jsonl` (3 award units / 41 winners; CHECK PASSED; 6 untagged, 15%). It contains only the three verified NEAR software allocations. The upcoming event, Coinbase bounties, Agents Without Masters and NEARCON Agent Wars leads are excluded because their rosters are incomplete, unresolved or not yet judged. Validation is in `compact_corpus_validation_NEAR_2026_10_26.json`; `compact_corpus.py` is included for reproducibility.
