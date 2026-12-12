from pathlib import Path
import csv, hashlib, re, json
OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
BRANCH=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
REL='../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/'
heading='### 11 December 2026 — lower four-band comparisons: 0.5–2.5 SD'
def readrows(name):
    return list(csv.DictReader((OUT/name).open()))
def link(label,name):
    assert (OUT/name).exists(), name
    return f'[{label}]({REL}{name})'
def image(label,name):
    return '!'+link(label,name)
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
old=BRANCH.read_text()
assert heading not in old, 'Entry already exists; do not append twice.'
protected={str(p):sha(p) for p in OUT.iterdir() if p.suffix in ['.png','.svg','.csv','.gz','.json']}
summary=readrows('preview_lower_half_SD_0p5_2p5_9_25_EW8_summary.csv')
for n in [10,12,16]:
    other=readrows(f'preview_lower_half_SD_0p5_2p5_9_25_EW{n}_summary.csv')
    assert [(x['cohort'],x['own_band'],x['players'],x['drafts']) for x in summary]==[(x['cohort'],x['own_band'],x['players'],x['drafts']) for x in other]
parts=['''
### 11 December 2026 — lower four-band comparisons: 0.5–2.5 SD

**Why we tried this:** Earlier exploration asked whether we had placed the proposed band of excellence too high: many recorded draftees fall below 2 SD. After inspecting the 1.5–3.5 SD overlays and the three-band versions without purple, Charles asked to shift the displayed range downward. The question was whether players in narrower, lower own-performance bands show different draft-rate patterns across teammate environments, and whether the apparent upper-peer-tail behavior depends on where we place the own-performance band. This is part of locating a useful empirical comparison, not choosing settings to obtain a desired inverted U.

**Sequence and documentation:** We first created 10- and 12-bin previews, then added 8 and 16 equal-width bins at Charles's request. Charles initially asked us to preserve these previews without appending the branch record. He subsequently requested the pool-size distributions and has now authorized documenting both steps. The existing filenames retain their preview prefix so links and historical artifacts remain stable. Their provenance files' statements that the branch record was unchanged describe the creation-time checks; those files have not been rewritten to conceal the later documentation update.

**What the four colors mean:** Gray = 0.5 ≤ own PPM z < 1.0; green = 1.0 ≤ z < 1.5; blue = 1.5 ≤ z < 2.0; orange = 2.0 ≤ z < 2.5. Here z is the saved within-season standardized points-per-minute measure. These are mutually exclusive half-SD bands, not four different bin widths. Colors identify own-performance bands; equal-width bins divide the LOO teammate-performance horizontal axis. The color scheme is specific to these figures: green here means 1.0–1.5 SD, whereas green meant 2.5–3.0 SD in the preceding upper-band overlays.

**What stayed fixed:** Expanded 2009–2025 college sample, recorded draft outcomes through 2025, all eligible teams, more than ten recorded games per team-season, at least 20 player-team-season minutes, and one final eligible observed team-season per player. Own scores and leave-one-out (LOO) teammate scores come from the same saved membership file; inherited peer winsorization was not changed. Peers are defined using the eligible full team-season before selecting focal players' final seasons or own-performance bands. Showing a different focal band does not change its members' teammate environments.

All four versions use the same peer-axis endpoints (approximately −0.6140 to 0.6491), with 8, 10, 12 or 16 equal-width subdivisions shared across bands and panels. They retain a common 0–60% vertical scale, drafted/player counts, and pointwise 95% Wilson intervals. Hollow markers mean fewer than ten players; arrows mark interval limits above the display. Full limits are saved in the count tables. Lines connect proportions and are not fitted models; small horizontal offsets separate the colors visually.

**Two cohort views:** Left = full expanded cohort. Right = remove every player whose selected final season is 2024 or 2025, including recorded draftees. Retained players keep the same scores and bin assignments. This checks sensitivity to recent cohorts with shorter follow-up, but also changes cohort composition. Zero means no recorded draft selection through 2025; neither panel establishes lifetime nonselection, and the exclusion is not a censoring correction. The class-based alternative remains unrun because usable historical class labels were not found in the saved sources.

#### Who is in these four bands?
'''.strip()]
for cohort,label in [('Full','Full 2009–2025 view'),('Earlier','Excluding 2024–2025 final seasons')]:
    rows=[x for x in summary if x['cohort']==cohort]
    parts.append('**'+label+':** '+f"{sum(int(x['players']) for x in rows):,} players and {sum(int(x['drafts']) for x in rows):,} recorded draftees across the four bands.\n\n"+
                 '\n'.join(f"- {x['own_band']} SD: {int(x['players']):,} players, {int(x['drafts']):,} drafted ({100*float(x['rate']):.2f}%)." for x in rows))
parts.append('''
The cohort exclusion removes 1,786 players from these bands: 72 recorded draftees and 1,714 players with no recorded selection through 2025. These bands extend below the original top-7% window; the historical branch name does not mean this new comparison is restricted to the top 7%.

#### What we learned from the four-band comparisons

1. **The overall draft rate increases across these own-performance bands.** In the full sample the band rates are 3.72%, 7.68%, 11.27% and 17.66%. That is useful context for the peer-environment comparisons, but band averages do not establish an environmental effect.
2. **The peer-tail pattern is not the same in every band.** The green 1.0–1.5 SD band's final segment rises in both cohort views at all four bin counts. At eight bins, the full view rises from 13/151 (8.6%) to 9/70 (12.9%), and the earlier-season view from 12/123 (9.8%) to 9/55 (16.4%). This is a local tail observation, not a claim that the entire curve is monotonic or that stronger peers cause better outcomes.
3. **A downturn in the blue 1.5–2.0 SD band is not uniform across views.** At eight bins the full final pair declines from 16/105 (15.2%) to 4/32 (12.5%), while the earlier-season pair is nearly flat: 16/91 (17.6%) to 4/23 (17.4%). At sixteen bins the earlier-season endpoint rises slightly, from 2/12 (16.7%) to 2/11 (18.2%). This is why we retain alternative binning rather than present one endpoint as definitive.
4. **The orange 2.0–2.5 SD tail remains boundary-sensitive.** In the full view, ten bins give 6/21 (28.6%) followed by 2/16 (12.5%); twelve bins give 1/12 (8.3%) followed by 2/14 (14.3%). Both use the same people. The two overlapping bands, 1.5–2.0 and 2.0–2.5 SD, exactly reproduce the corresponding earlier upper-band curves at each bin count.
5. **More bins reveal detail but reduce support in individual cells.** All cells in the 8- and 10-bin comparisons have at least ten players. At twelve bins, the earlier-season orange tail has nine. At sixteen bins, the full orange view has one cell below ten, and the earlier-season orange view has two. All four versions have no empty cells. The intervals remain pointwise and do not account for teammates sharing environments or incomplete draft follow-up.
6. **These comparisons do not yet locate or validate the band of excellence.** They help identify which patterns deserve a bounded follow-up check. Half-SD bands make players more comparable on observed scoring performance, but do not hold performance exactly constant or balance other characteristics. LOO teammate performance is a descriptive environment measure, not a fitted congestion term. No causal effect, model threshold, or preferred band/bin count has been established.

#### Preserved figures and supporting files

Every version below remains available. Each figure contains both cohort views.
'''.strip())
for n in [8,10,12,16]:
    prefix=f'preview_lower_half_SD_0p5_2p5_9_25_EW{n}'
    parts.append(f'**{n} equal-width peer bins**\n\n'+image(f'Four lower own-performance bands, {n} equal-width peer bins',prefix+'_overlay.png')+'\n\n'+
        ' · '.join(link(label,prefix+suffix) for label,suffix in [('PNG','_overlay.png'),('SVG','_overlay.svg'),('counts and full intervals','_counts.csv'),('band summaries','_summary.csv'),('player membership','_membership.csv.gz'),('settings and provenance','_provenance.json')]))
parts.append('Reproduction: '+link('four-band builder','build_lower_half_SD_preview.py')+'. Use its --bins option with 8, 10, 12 or 16. The builder itself does not update the branch record.')
parts.append('''
### 11 December 2026 — how large are the LOO teammate pools in those four bands?

**Question and motivation:** Charles next asked to see the distribution of LOO pool sizes for the same four own-performance bands. After comparing draft rates across teammate-performance environments, we wanted to understand how many eligible teammates actually contribute to each player's LOO average, and whether the bands are built from substantially different-sized pools.

**What a pool size means:** Count all eligible players on the focal player's selected team in that season, then subtract the focal player. Teammates can have any own-performance score and need not themselves be in their final season. The four-band restriction applies to the focal players being plotted, not to their peers. These are observed eligible teammate counts after the game-coverage and minutes filters, not official roster headcounts, numbers of simultaneous on-court players, or numbers of players in a plotting bin.

**How the distribution is weighted:** Each focal player contributes once, using the size of his selected final-season LOO pool. Several focal players can represent the same team-season. Thus these histograms describe the pool sizes experienced by players in each band; they are not an equal-weighted census of distinct team-seasons. Bars show the percentage of players in that band with a given integer pool size. The left/right cohort definitions are exactly the same as in the four-band draft-rate plots, and retained players keep their original pools.

**How we checked the counts:** Reconstructed the eligible 2009–2025 player-team-season data from the box-score source using the existing pipeline functions and the same filters. This yielded 72,490 eligible player-team-season records. Selecting final eligible records reproduced all 28,355 saved player identities and their outcomes; scores agreed to numerical precision. All teammate scores were finite and within-team-season counts matched distinct player counts. Pool sizes were calculated before final-season and focal-band selection, then joined to the saved players. This verifies the denominators used here without treating the restricted display as the roster.

#### Findings

- In every band, in both cohort views, the **median is 11 other eligible teammates**, and the **middle 50% is 10–12**.
- Full-sample mean pool sizes, from the lowest own-performance band to the highest, are **11.28, 11.23, 11.28 and 11.23**. Earlier-season means are **11.22, 11.14, 11.25 and 11.18**.
- Full-sample ranges are **8–18, 7–17, 7–18 and 7–17**. Earlier-season ranges are the same except that the highest band's maximum is 16.
- The distributions are descriptively very similar across bands. This check does not suggest a large difference in typical pool size as the explanation for differences among the band curves.
- Similar counts do not mean similar teammate performance or identical competitive circumstances. Nor do these marginal distributions rule out pool-size associations within particular peer-performance bins. We have not fitted or adjusted a model for pool size, or conducted a formal distribution-equivalence test.

#### Pool-size figure and saved evidence
'''.strip())
prefix='preview_LOO_pool_sizes_0p5_2p5_9_25'
parts.append(image('LOO teammate pool-size distributions across the four own-performance bands',prefix+'_distribution.png'))
parts.append(' · '.join(link(label,prefix+suffix) for label,suffix in [('PNG','_distribution.png'),('SVG','_distribution.svg'),('integer-size frequencies','_distribution.csv'),('summary statistics','_summary.csv'),('focal-player membership and sizes','_membership.csv.gz'),('all eligible team-season sizes','_all_team_season_sizes.csv'),('reconstruction checks and provenance','_provenance.json')])+' · '+link('reproduction','build_lower_band_LOO_pool_sizes.py'))
parts.append('''
#### Where this leaves us

The requested lower four-band comparisons and pool-size check are complete and now recorded together. The band comparisons show that descriptive peer-environment patterns vary with own performance and that some tail features are sensitive to bin boundaries and cohort choice. The pool-size check shows that typical numbers of eligible teammates are similar across these bands. It does not resolve the composition of those pools or identify the model's congestion mechanism.

Every 8-, 10-, 12- and 16-bin version, every preceding upper-band plot, and the pool-size figure and data remain preserved. No canonical sample, preferred band, model threshold or manuscript text has changed. The next decision is which substantive comparison to investigate or present; this entry does not authorize another sweep or silently lock a favorite plot.
'''.strip())
addition='\n\n'+'\n\n'.join(parts)+'\n'
# Validate every new local artifact link before altering the record.
links=re.findall(r'\]\(([^)]+)\)',addition)
assert all((BRANCH.parent/p).resolve().exists() for p in links)
intro='''**Latest exploration update — 11 December 2026:** The lower four-band comparison (0.5–2.5 SD) is now documented at 8, 10, 12 and 16 equal-width peer bins, together with its LOO pool-size check. See the dated sections at the end of this record. All versions remain preserved; these are exploratory additions, with no manuscript or canonical-setting changes.

'''
# Insert a current pointer, keeping the original starting status and history intact.
first_break=old.index('\n')+1
new=old[:first_break]+'\n'+intro+old[first_break:]+addition
backup=OUT/'branch_record_before_lower_four_band_and_pool_size_update_20261211.md'
if backup.exists():
    assert backup.read_text()==old, 'Unexpected existing backup.'
else:
    backup.write_text(old)
BRANCH.write_text(new)
assert BRANCH.read_text()==new
assert all(sha(Path(p))==h for p,h in protected.items()), 'An existing artifact changed.'
print(json.dumps({'updated':str(BRANCH),'new_links_checked':len(links),'existing_artifacts_unchanged':len(protected),'history_backup':str(backup),'added_words':len(addition.split()),'success':True},indent=2))

