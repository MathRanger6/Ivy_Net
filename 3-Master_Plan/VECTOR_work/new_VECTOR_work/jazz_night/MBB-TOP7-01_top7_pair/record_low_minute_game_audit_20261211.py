from pathlib import Path
import pandas as pd
import hashlib,re,json
OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
B=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
P='audit_low_minutes_z2_2p5_EW8_bins7_8_20261211'
REL='../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/'
a=pd.read_csv(OUT/f'{P}_player_audit.csv')
v=pd.read_csv(OUT/f'{P}_minute_validity_flags.csv')
lo=a[a.audit_under_200_minutes].sort_values(['peer_bin','minutes'])
assert len(a)==50 and len(lo)==14 and v.missing_minutes_without_dnp.sum()==0 and v.nonpositive_minutes_positive_points.sum()==1
heading='### 11 December 2026 — low-minute game-coverage audit in the 2.0–2.5 SD upper peer bins'
old=B.read_text();assert heading not in old
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
protected={str(p):sha(p) for p in OUT.iterdir() if p.suffix in ['.png','.svg','.csv','.gz','.json']}
def link(label,suffix):return f'[{label}]({REL}{P}{suffix})'
entry=heading+'''

**Question:** The comparability check found almost identical mean own PPM z in peer bins 7 and 8 of the 2.0–2.5 SD band, but substantially different recorded minutes. Charles asked us to inspect the low-minute players and their game coverage before changing any filters. We wanted to distinguish limited recorded participation from missing game records, inspect suspicious minute values, and understand what selecting the final eligible season actually retained.

**Scope and rules:** Audited all 50 players in those two fixed EW8 bins: 31 in bin 7 and 19 in bin 8. For organizing the inspection, flagged the 14 with **fewer than 200 recorded season minutes** (five in bin 7, nine in bin 8). This is an audit flag, not a proposed or applied eligibility threshold. The audit retains every player and the original outcomes, scores, peer pools and bin memberships.

**Sources and checks:** Read the saved ESPN player boxes, schedule and team boxes. Reproduced all 50 players' saved points and minutes exactly. Compared distinct team games with games marked completed in the saved schedule and with the saved team boxes; counted positive-minute appearances, explicit did-not-play entries, missing minute values, player-row absence and duplicate game rows. Inspected dates and later observed team-season records. Summed team player points and minutes as internal checks. These files share a source and may share omissions: agreement is not an independent verification of complete official seasons.

#### What we found about the low-minute group

**Low-minute records are more concentrated in the highest peer bin.** They are 5/31 (16.1%) of bin 7 and 9/19 (47.4%) of bin 8. After excluding 2024–2025 final seasons, they are 2/28 (7.1%) and 6/13 (46.2%). All 14 have no recorded draft selection through 2025. This describes the existing sample; it does not justify removing negative outcomes or treating 200 minutes as a validated cutoff.

**This is largely different from the old one-game team-season problem.** The 14 selected team-seasons have 31–36 captured team games. Thirteen of the fourteen player cases have every game marked completed in their saved team schedule represented in the player-box collection; the exception is Brandon Reese's Syracuse 2011 team-season, with 34 captured games versus 35 completed schedule games. Its missing game is dated 21 November 2010. All 14 have matching game sets between their captured team player boxes and saved team boxes.

The players themselves have positive recorded minutes in only **3–21 games**, and many explicit did-not-play entries. Their mean minutes per positive-minute game range from about 2.2 to 15.0. Low totals are therefore often consistent with limited participation recorded by the source, rather than an entire team-season being represented by one isolated game. Did-not-play codes do not establish whether someone was a reserve, injured, unavailable, or had departed the program.

**The row-level accounting is below.** “Player rows” counts distinct games with a row for that athlete; it includes did-not-play entries. “Played” means strictly positive recorded minutes, not all official appearances. “DNP” counts explicit did-not-play entries. These columns need not add exactly: a zero-minute row without a DNP flag is a separate possibility.

| Player | Season | Peer bin | Minutes / points | Player rows / team games | Played | DNP |
|---|---:|---:|---:|---:|---:|---:|
'''
for x in lo.itertuples():
 entry+=f'| {x.athlete_display_name} | {int(x.season)} | {int(x.peer_bin)} | {x.minutes:g} / {x.points:g} | {int(x.player_games)} / {int(x.team_games)} | {int(x.positive_minute_games)} | {int(x.explicit_dnp_rows)} |\n'
entry+='''
For example, Evan Wilson's 2025 Akron record has 35 total minutes across ten positive-minute games and 25 DNP entries; all 35 completed schedule games are captured. C.J. Henry's 2010 Kansas record has 73 minutes across 13 positive-minute games, plus 23 DNP entries across a 36-game captured schedule. Those patterns differ from the old sparse-team coverage problem.

#### A concrete minute-quality problem remains

**Roberts Berze, McNeese 2024:** On 5 December 2023 (game 401579010), the source records **eight points, zero minutes, starter=True and did_not_play=False**. The team's player minutes sum to only **60**, even though their points sum to the recorded team score. Those eight points enter his saved season numerator, while that game's zero contributes nothing to his minute denominator. His current 71 points / 121 recorded minutes therefore has a known minute-quality concern. We have not invented replacement minutes, recalculated PPM, removed the game or player, or changed any peer measure.

**Myles Rasnick, ETSU 2019:** One captured team game on 24 November 2018 (401088867) has only **51 total recorded player minutes**, despite point totals agreeing with the team score. Rasnick is explicitly marked DNP in that game, so this does not establish missing minutes for him personally. It does flag minute quality in the surrounding team records, which can matter for teammate PPM.

Across all 50 selected players' game rows, **391 missing-minute fields coincide with explicit DNP flags**, and none has positive points. There are no missing-minute rows without DNP, and no duplicate player-game rows. The Berze game is the sole selected-player row with nonpositive minutes and positive points. Thus the problem found here is not a blanket failure to parse missing minutes; it includes a specific zero-minute scoring inconsistency and some team-level minute anomalies.

The broader 50-player audit also finds a low team-minute-total game for Nych Smith's Winthrop 2019 team-season, and a team point-sum discrepancy for Jeremy Senglin's Weber State 2017 season. Nine of the 50 players' team-seasons have at least one completed schedule game absent from the player boxes (eight players in bin 7, one in bin 8). These flags remain recorded for follow-up; none was silently filtered away. Complete game counts alone do not certify valid minutes.

#### Final eligible season is not necessarily the last appearance in the raw collection

None of the 50 has a later **eligible** team-season under the existing rules. None has another team in the same selected season in the saved box collection. However, five have later observed records that fail eligibility, including four of the 14 low-minute players:

- **Brandon Reese:** selected Syracuse 2011 has 20 minutes; Syracuse 2012 has 19 minutes and fails the 20-minute requirement. The selected season is consequently 2011.
- **Davin Francis:** selected FDU 2024 has 66 minutes; FDU 2025 has 14 and fails the minutes requirement.
- **Myles Rasnick:** later raw rows labeled Maryville TN occur in 2022, 2023 and 2025, with one captured team game in each season; these fail the team-game requirement. These are recorded identity-linked rows, not independent confirmation of his later career chronology.
- **Kadeem Green:** a later raw row labeled Ryerson in 2016 has zero minutes and only one captured team game.
- **Connor Schroeder** (305 minutes, outside the under-200 flag): a later Lynchburg 2018 record has one captured team game, so it is ineligible.

These examples clarify the existing final-eligible-season rule. They do not establish that the selected season was the player's terminal college season, his highest-minute season, or the season most relevant to a draft decision. No final-season selection rule was changed.

#### What this means for the band-of-excellence question

We now have evidence for two distinct issues that should remain separate:

1. Some high-PPM observations reflect small totals of recorded play in otherwise broadly captured team-seasons. A high scoring rate over 20–73 minutes does not have the same observational support as a similar rate over 800–1,000 minutes. This can affect the interpretation of a PPM-based “comparable performance” band without making those players intrinsically erroneous.
2. There are specific minute-quality flags, especially Berze's zero-minute scoring game, that need source verification. Correcting an erroneous denominator is a different decision from imposing a higher participation threshold.

We have not shown that these issues explain the whole draft-rate downturn. We also have not shown that high-peer environments caused limited minutes. Role, participation, collection coverage and the possibility that playing time is part of the peer mechanism remain distinct explanations. The current BOE borders stay provisional.

**Next bounded step proposed, not performed:** Verify the flagged minute/score games against an authoritative game box before proposing corrections. Then decide, separately, what level of observed participation makes PPM a sufficiently supported measure for the intended comparison. Any subsequent restriction should have an explicit measurement rationale, preserve the original figures as sensitivity references, and say whether it filters focal players only or also rebuilds teammate environments. Do not choose a minutes threshold because it strengthens or removes the downturn.

#### Saved evidence and preservation

'''+ ' · '.join(link(label,suffix) for label,suffix in [
('All 50 player audits','_player_audit.csv'),('cohort/bin summaries','_summary.csv'),('minute-validity flags','_minute_validity_flags.csv'),('selected players’ raw game records','_focal_game_records.csv.gz'),('game-by-game presence against team records','_team_game_player_presence.csv'),('missing team games','_missing_team_games.csv'),('later team-season histories','_observed_player_team_season_history.csv'),('matched schedule records','_matched_schedule_rows.csv.gz'),('provenance','_provenance.json')])+f' · [reproduction]({REL}audit_low_minute_upper_peer_games.py)'+'''

**Validation and return point:** All 50 saved minute and point totals reproduced; the selected season has no later eligible record for any audited player. Sources, all current plots and prior artifacts are preserved. No new eligibility rule, imputed minute value, outcome change, revised peer pool or manuscript edit was made. The audit is complete; source verification of specific flagged games remains open.
'''
for path in re.findall(r'\]\(([^)]+)\)',entry):assert (B.parent/path).resolve().exists(),path
backup=OUT/'branch_record_before_low_minute_game_audit_20261211.md'
if not backup.exists():backup.write_text(old)
else:assert backup.read_text()==old
new=old.replace('**Latest exploration update — 11 December 2026:**','**Previous exploration update — 11 December 2026:**',1)
pos=new.index('\n')+1
pointer='\n**Latest exploration update — 11 December 2026:** Game-coverage audit of the 2.0–2.5 SD upper-peer bins is complete. Most low-minute cases have broad team coverage and explicit DNP records; specific minute-quality errors and final-eligible-season edge cases are now documented at the end. All plots and filters are unchanged.\n'
new=new[:pos]+pointer+new[pos:]+'\n\n'+entry+'\n'
B.write_text(new)
assert B.read_text()==new and all(sha(Path(p))==h for p,h in protected.items())
print(json.dumps({'saved':str(B),'preserved_artifacts':len(protected),'new_links_verified':len(re.findall(r'\]\(([^)]+)\)',entry))},indent=2))

