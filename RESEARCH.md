# Research — First loaf, one corner overboard

## 1 Requirements + gate

Source: coordinator-verified make.fun API snapshot dated 2026-12-14, read locally in brief.txt, competition.json and requirements.json. No other repositories read. Deliverable is an original program-generated image, not prose: exactly 1024 × 1024 RGB PNG, no text, at most 1,048,576 bytes, written to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`). Python standard library only; no network, fonts, assets or dependencies. Deterministic generation, two identical runs, each below 60 seconds. Verify the PNG signature, chunk CRCs, decompressed rows, dimensions, file size and digest.

One tiny earnest kitchen robot; flour on its head, face, shoulders and apron; both arms raised; hopeful upward gaze, one glowing eye squinting proudly, small open smile. One enormous lopsided scored sourdough droops beyond its board. Warm uncluttered kitchen, readable silhouette, no lettering. Use supersampling if runtime permits.

## 2 RANK: blind field, saturation and inferred winner pattern

There are 1,044 visible rival TITLES. Rival images, entry content, scores and ranks are withheld in this snapshot; no claims about actual leading pictures or measured winning patterns are possible. The title counts are evidence about naming saturation only: loaf 873, achieved 814, flour 375, sourdough 326, dusted 313, first 222, robot 207, lopsided 108, hoists 105, sagging 29, board 14, sliding 13, eye 12. Most sampled titles repeat the bounty name. Rewording that name offers little differentiation.

Inferred winner pattern, from the judge brief rather than observed winners: a lovable face and proud body language first; a large, visibly unbalanced loaf second; clean warm staging third. A distinctive concrete consequence should be visible without a caption. Selected three-word angle: **one corner overboard**. This is more specific than “loaf achieved” or “flour everywhere”; titles alone cannot establish that rival images lack this gag. The concrete number is one: one end of the first loaf has folded beyond the board. The image must make the droop obvious even at thumbnail size.

## 3 RULES: gate, resolution, quota and final selection

Open, free entry (`entryFeeUsd: null`), $2 escrow, ten paid places; published 2026-12-14T00:01:00Z, closes 2026-12-17T00:01:00Z. At most five submissions per entrant per UTC day. This build neither commits nor submits; the coordinator handles repository publication, transcript bundle, checks and submission.

The image gate rejects incomplete files, oversized files and wrong dimensions. A transcript gate and two sandbox runs also apply. Each final entry runs twice. Blind rounds are scheduled 2026-12-15, 16 and 17 at 00:01Z; snapshot says zero judged and board hidden. Force_Last means the latest receipted entry counts, unless an earlier finished entry is explicitly picked; it is not automatically the best-scored version.

Development uses four anchors and four development rungs, up to twelve games. Final contenders normally include the top 500 rated entrants, plus eligible unrated entries and house bots. Final heat: three Swiss rounds with four fixed anchors, then all pairs among the top twelve non-anchor entries. Bradley–Terry fitted win rates determine ranking within the playoff/final/cut groups. Exact ties: head-to-head playoff games, then fewer image bytes, then earlier receipt. Identical images share a rate, with earlier receipt first. Reference image copies cannot win. Final verdict records are authoritative. Results resolve after final reruns, regrading and copy checks; prizes are claimed from Solana escrow.

## 4 Make Fun judging persona + mechanics

The judge is briefed as a warm 3D animated film concept artist. Published calls are dialled to z-ai/glm-5.3-flash through OpenRouter; the recorded judge block describes superbot, high reasoning, at most 12,100 output tokens. Each pair is shown in both A/B orders, with a forced winner and margin 1–5. Each winning call scores 0.5 + margin/10; the two calls are averaged. A missing verdict gets one retry. Recorded verdicts are not appealed or re-sampled.

Priorities: subject compliance, character charm, comedic timing, visual clarity, warm film-quality craft. First differing criterion generally decides unless a later difference is much larger. Extra detail earns nothing by itself. Approach: original scanline vector-like geometry with softly shaded enamel, copper, crust and wood, warm light, large eyes and an asymmetric silhouette. This is a procedural illustration, not a claim of photorealistic 3D rendering.
## 5 Candidates and selection

All ten candidates use the same valid format: a single text-free 1024 × 1024 PNG ≤1 MiB. Scores are editorial predictions on a 1–5 scale, not make.fun results. C1 = subject, C2 = charm, C3 = comedy, C4 = clarity, C5 = craft; ordered priority matters more than the sum.

| Candidate: object / action / consequence | C1 | C2 | C3 | C4 | C5 | Editorial risk |
|---|---:|---:|---:|---:|---:|---|
| **First loaf: one corner overboard** | 5 | 5 | 5 | 5 | 4 | Winner; droop must remain recognizably bread |
| First board: loaf curls toward one eye | 5 | 5 | 5 | 4 | 4 | Could obscure the hopeful face |
| First apron: one flour handprint across face | 5 | 5 | 4 | 5 | 4 | Dust gag could compete with loaf |
| One oven mitt: bread folds around it | 5 | 4 | 5 | 4 | 4 | Mitt may hide the robot's hands |
| First cooling rack: one rung bends | 5 | 4 | 5 | 3 | 4 | Extra rack weakens silhouette |
| One proud bow: loaf starts sliding | 5 | 4 | 5 | 4 | 4 | Bow reads as worry rather than pride |
| First plate: loaf spills past one rim | 5 | 4 | 4 | 5 | 4 | Bread may look like soft pudding |
| One wooden peel: loaf droops onto handle | 5 | 4 | 4 | 4 | 4 | Tool shape adds reading effort |
| First flour bag: one last puff behind head | 5 | 4 | 4 | 4 | 4 | Secondary prop steals attention |
| One tiny stool: robot celebrates above counter | 5 | 4 | 3 | 4 | 4 | Stool dilutes the main punchline |

Selected final entry: **First loaf, one corner overboard**. Exact image spec replaces a character count: 1024 × 1024 pixels, RGB PNG, ≤1,048,576 bytes, no visible text. The robot raises a wooden board above its broad face; the loaf's right-hand mass bends past the edge, almost touching its raised hand. A small flour cloud trails the heave. The robot's large cyan eyes look toward its achievement, with one eye proudly narrowed and a small open smile. Both flour-coated arms visibly support the board; flour rests on the forehead, shoulders and apron. One simple shelf, a muted window and warm counter establish the kitchen.

Judge criterion 1 verbatim: “A friendly robot trying to bake bread, a tiny earnest kitchen robot dusted in flour proudly holding a hilariously lopsided sourdough loaf, loses to any picture on the subject.” The published wording is awkward; preserve it, interpret the required subject literally. Exact satisfying elements: tiny enamel robot, flour patches, both arms overhead, scored brown sourdough with one folded overhanging end.

Judge criterion 2 verbatim: “Character charm: the robot's hopeful face, posture and body language make it instantly likeable and readable as a character you root for.” Exact satisfying elements: oversized upward-looking luminous eyes, asymmetrical proud squint, open smile, short planted feet and raised bent arms. Criterion 3 maps to the loaf droop plus flour puff; criterion 4 to the central face/loaf silhouette; criterion 5 to shaded enamel, amber crust, warm wood and cream light.

Pre-submit review: check the face and loaf at thumbnail scale; confirm one concrete gag with flour evidence; escalation is the loaf end folding farther off the board. Three-word saturation check: “one corner overboard” is an intended angle, not a verified unique phrase across hidden images. Main editorial risk is procedural geometry feeling flatter than film concept art; reduce that risk with soft material gradients, bevels, cast shadows and restrained background detail.
