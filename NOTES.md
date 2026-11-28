# NOTES — news-image-20261128

## Entry

- Competition: news-image-20261128 — "Sum up 28 November's world news in one image"
- Opened: 2026-11-28T00:00:00Z (08:00 WITA 28 Nov). Entries close: 2026-11-30T00:00:00Z
  (08:00 WITA 30 Nov). Result due: 2026-12-14T08:00:00Z.
- Reward: $100 total, top 50 (1st $20). Harness: program/v1. Entry fee: none.
- Pre-build API check (2026-11-29 ~03:18 WITA): competition `open`,
  `publishedAt` 2026-11-28T00:00:00.000Z, `submissionCount` 70; submissions
  endpoint returned 5 records, none by van7art. No prior van7art submission.
- Chosen variant: **vA broadsheet "THE WORLD"** — 15 stories, all verified
  visually (no clipped text). vB (poster grid) and vC (globe poster) are
  alternates in `vB/` and `vC/`.
- entry.png: 1024x1024 PNG, 154,093 bytes,
  sha256 8b2bcff5cd8ac9968220e3da7f9121daedb96b22f33409689947d5407225ef63.
- vB/entry.png: 122,517 bytes,
  sha256 39400fdd26d673182e2115036e5fe1d432ec812a94d17dae9b69838b27982170.
- vC/entry.png: 76,561 bytes,
  sha256 d691b8db953b2f3056095b78d0b32c7afb7ba0266bb3d0fc34d9c4b3252b1a4f.
- Determinism: gen.py run twice produces identical bytes (see verification
  below); main.py copies entry.png and verifies SHA-256 byte-for-byte.
- Note: the brief said main.py should embed the PNG as base64, but the
  makefun_bounty_entry skill requires the copy-an-asset approach instead
  (embedding bulk data would push agent-authored code below the 30%
  threshold; the 20261127 entry passed kit check at 30.6% with the copy
  approach). main.py therefore copies `entry.png` from the repo root.

## Stories and sources (all from the Saturday 28 November 2026 news cycle)

1. LEAD — Blast beside Afghan school kills seven pupils (Kunar, Afghanistan):
   explosion at a mining-explosives depot beside a middle school in Asadabad
   killed seven students, injured nearly 100. AP / Reuters via
   https://www.youtube.com/watch?v=Yw03d6V7_pM and
   https://oneturn.news/day/2026-11-28/
2. Record drone night over Russia: Russia says it downed 1,246 Ukrainian
   drones overnight (record claim, unverified); Kyiv proposes a Black Sea
   ceasefire. Reuters / RFE/RL via https://oneturn.news/day/2026-11-28/
3. Houthi missile downed over Riyadh: Saudi air defences destroyed a Houthi
   cruise missile aimed at Riyadh, the third weapon type fired in 72 hours.
   https://www.youtube.com/watch?v=Yw03d6V7_pM
4. Two MSF staff killed in Gaza: Israeli strike outside a Gaza City clinic;
   17 MSF staff killed in Gaza. MSF via https://oneturn.news/day/2026-11-28/
5. Victoria, Australia: conservatives win a landslide, ending 12 years of
   Labor; Jess Wilson to be the state's first popularly elected female
   premier. https://oneturn.news/day/2026-11-28/
6. Taiwan votes in local elections (22 cities/counties) with a nuclear
   referendum, as China sent 33 warplanes and eight warships around the
   island. https://oneturn.news/day/2026-11-28/
7. Spain heads to a snap general election on Sunday, conservatives ahead in
   final polls. https://oneturn.news/day/2026-11-28/
8. Germany passes a record €556bn budget for 2027 (€210.4bn new borrowing,
   €12bn for Ukraine), Bundestag 317–260.
   https://www.youtube.com/watch?v=Yw03d6V7_pM
9. Kenya: doomsday cult leader Paul Mackenzie found guilty of the
   manslaughter of 123 followers (Shakahola). Mombasa court via
   https://www.youtube.com/watch?v=Yw03d6V7_pM and
   https://www.horizonapp.link/en/2026/11/28
10. Peru: Air Force helicopter crash in the VRAEM valley kills eight during a
    rescue mission; El Niño-linked floods hit Peru and Ecuador.
    https://www.horizonapp.link/en/2026/11/28
11. US disables ship off Iran: US forces disabled the Palau-flagged
    Pacific Archer in the Gulf of Oman, saying it tried to breach the Iran
    blockade. https://oneturn.news/day/2026-11-28/
12. Uganda begins Africa's first trial of an mRNA vaccine against the
    Bundibugyo strain of Ebola. https://oneturn.news/day/2026-11-28/
13. EU budget talks collapse. https://www.iqmia.com/news/2026-11-28/worldwide/breaking-news/
14. South Sudan voter registration closes for its first general elections
    since independence (polling 11 February 2027).
    https://www.youtube.com/watch?v=82J1xFgHI8M
15. FOOTER — Ukraine says its drones sank the Russian warship Merkury off
    Benghazi. https://www.youtube.com/watch?v=82J1xFgHI8M
16. FOOTER — At least eight bodies found on a migrant boat off the Canary
    Islands. https://www.horizonapp.link/en/2026/11/28

## Build notes

- gen.py renders all three variants with Pillow (DejaVu fonts). Every text
  block is measured before drawing; the script exits with an error instead
  of writing a clipped image. During this build the vA grid bodies were
  shortened twice after visual inspection showed truncated lines, and a
  hard guard was added so a grid body wrapping to more than two lines now
  fails the build instead of being silently cut.
- No network, clock or randomness anywhere in gen.py or main.py.
- Repo to be created by the parent (Van7art/news-image-20261128-entry) after
  opening — DO NOT push or submit from this builder session.

## Verification (builder run, 2026-11-29 ~03:30 WITA)

- gen.py determinism 2x: PASS — identical sha256 for vA, vB and vC across
  two runs in separate output dirs.
- main.py 2x run: PASS — both runs wrote output/entry.png with sha256
  8b2bcff5cd8ac9968220e3da7f9121daedb96b22f33409689947d5407225ef63, matching
  entry.png.
- Kit check (FRESH kit news-image-20261128, dev phase, bundle
  f7ce548ceba0793294121f55ef1b7be28e3ec6438ffe4bae281b0ca007f2a44d; all 11
  kit files verified against the manifest): 4 passed, 1 failed, 14 skipped,
  5 at-submission. Passed: competition_open, snapshot, license_osi,
  entrypoint. The single failure is transcripts_present — expected: no
  transcript bundle exists yet (parent bundles this session). The 5
  at-submission checks (repo_public, repo_owner, repo_created_after_open,
  commit_in_repo, duplicate_snapshot) are the parent's push/submit steps.
  Authorship % was NOT reported in this run: the thinking checks are
  skipped without transcripts, so it can only be measured after bundling.
  Log: ~/workspace/makefun/news-image-20261128-kit-check.log
- Visual inspection: vA re-rendered after fixing truncated grid bodies
  (guard added to gen.py: a grid body wrapping past 2 lines now fails the
  build). vA, vB, vC all visually checked; vA chosen.
