# Medium-match log

**YOU ARE HERE.** Screenshot evidence for the 95 medium matches. Machine split is in `pattern_split.csv`. Do not change the review sheet's `your_call` from this log until Charles says so.

| Step | Task | Status |
|---|---|---|
| 1 | Save author JSON and affiliation years on the review sheet | Done, 3 Dec 2026 |
| 2 | Split the 95 into matcher bug vs real year miss | Done, this file |
| 3 | Add biography or LinkedIn dates as screenshots arrive | Short list complete, through Sterling McLeod |
| 4 | Decide whether to repair the matcher before the chapter sample is frozen | Open |

## What the decision year is

The decision year is the last year the department pages list the person as an assistant. It is not set to a fixed year, and it is not a cap on time without promotion. Assistant years counted are the page years with an assistant rank.

Paolo Papotti is assistant at Arizona State in 2019 only. That is his decision year. Assistant years counted: 1. Arizona State has 85 people on the 2020 page, and he is not one of them, so the outcome is attrition.

## Split of the 95

Checked 3 Dec 2026 against the saved author JSON and the actual page years in `faculty_panel_with_pools.jsonl`.

The year check stops at the first affiliation whose name shares any word with the university slug. The slug contains "university", so the first affiliation that says "university" often supplies the years. The real school, later in the list, is never looked at. Twenty-one schools in this sheet also have no institution id in `openalex_inst_map.json`, including Arizona State, so those rows had nothing to match except that word.

| Pattern | People | Meaning |
|---|---|---|
| `would_be_HIGH` | 78 | The right school's paper years do overlap the page years. The scorer looked at a different affiliation. |
| `decision_after_last_affiliation_year` | 5 | Right school is on the record. The decision year is after the last paper year at that school. Paolo is here. |
| `decision_before_first_affiliation_year` | 4 | Decision year is one or more years before the first paper year at that school. |
| `page_years_outside_affiliation_years` | 1 | Malik Magdon-Ismail. Pages in 2000–2004 and 2024. Rensselaer paper years are 2011–2012. |
| `page_year_missing_inside_affiliation_span` | 2 | Inja Youn, Tadayoshi Kohno. The decision year sits in a hole in the paper years. |
| `university_name_not_on_record` | 5 | The roster university does not appear on this OpenAlex author. |

78 plus 17. The 17 are the ones a biography can still change. The 78 are a matcher repair, not a missing-data problem.

## Paolo Papotti

Screenshot: `screenshots/paolo_papotti_A5011336242_linkedin.png`

LinkedIn employment, as read from that screenshot:

| Place | Role | Dates |
|---|---|---|
| EURECOM | Assistant Professor (MDC), then Associate Professor, then Professor | Jun 2017 – present |
| 3IA Côte d'Azur | Chair of Artificial Intelligence | Sep 2024 – present |
| Arizona State University | Assistant Professor | Jan 2016 – Jun 2017 |
| Qurami | Scientific Director | Feb 2011 – 2016 |
| Qatar Computing Research Institute, HBKU | Research Scientist, then Senior Scientist | Feb 2012 – Dec 2015 |
| Roma Tre | Ph.D., Computer science | 2003 – 2007 |

Department page: assistant, 2019 only. OpenAlex Arizona State paper years: 2007, 2010, 2011, 2016, 2017. OpenAlex EURECOM paper years include 2019.

Same person. Not employed at Arizona State in the decision year. The 2019 page is a leftover. OpenAlex paper years are not a job history: they add Arizona State in 2007, 2010, and 2011, when LinkedIn has him at Roma Tre and then in Qatar.

## Hoda Naghibijouybari

Screenshots: `screenshots/hoda_naghibijouybari_A5081598692_linkedin_experience.png` and `screenshots/hoda_naghibijouybari_A5081598692_linkedin_education.png`

OpenAlex id `A5081598692`. Pattern on the split: `would_be_HIGH`. The year check locked onto University of California, Riverside. Binghamton is later in the affiliation list.

LinkedIn, as read from those screenshots:

| Place | Role | Dates |
|---|---|---|
| NVIDIA | GPU Memory Architect | Jul 2026 – present |
| Qualcomm | System/SoC Architect | Jan 2024 – Jul 2026 |
| Binghamton University | Assistant Professor | Aug 2020 – Jan 2024 |
| Bosch USA | Research Intern | Jul 2019 – Sep 2019 |
| University of California, Riverside | Ph.D., Computer Science | 2015 – 2020 |
| Iran University of Science and Technology | Master's, Electrical and Electronics Engineering | 2010 – 2012 |
| Amirkabir University of Technology | Bachelor's, Electrical and Electronics Engineering | 2006 – 2010 |

Department pages: assistant in 2022 and 2023. Decision year 2023. Binghamton's 2024 page has 55 people and she is not on it, so the outcome is attrition. That matches the January 2024 move to Qualcomm.

OpenAlex paper years: Riverside 2016, 2018, 2019, 2020. Binghamton 2020, 2021, 2022, 2023, 2024. The Riverside years do not overlap 2022–2023, which is why the match stayed medium. The Binghamton years do overlap both page years.

Same person, and she was employed at Binghamton in the decision year. This is the matcher stopping on an earlier school, not a stale page.

## Bill Wulf

OpenAlex id on our sheet: `A5067965159`. Pattern: `decision_after_last_affiliation_year`, last paper year 1995, decision year 2019. That author record is the one in the screenshots. It has one work and no ORCID.

Screenshots, in `screenshots/`:

- `bill_wulf_A5067965159_linkedin_woolf_header.jpg` and `bill_wulf_A5067965159_linkedin_woolf_experience.png` are a different person, Bill Woolf. Bachelor's in foreign affairs at Virginia, 1998–2002. Adjunct at George Mason and Mount Aloysius. Government career. Not the department-page name.
- `bill_wulf_A5067965159_csc1995_panel.png` is the only paper on the matched author: the 1995 ACM panel "Is computer science obsolete?", with Jim Browne of Texas and Bill Wulf of Virginia.
- `bill_wulf_A5067965159_openalex_work_W2050619947.png`, `bill_wulf_A5067965159_openalex_author.png`, and `bill_wulf_A5067965159_openalex_search.png` show OpenAlex filing that one abstract as the entire author. Works count 1. Affiliation years: 1995 only. The work's institution line is University of Virginia.

The 24-year gap is that single 1995 abstract against a 2019 department page. It is not a year he left. The matched author is a stub, not a career.

Wikipedia publications screenshot: `screenshots/bill_wulf_wikipedia_publications.png`. Those are W. A. Wulf, 1971 through 1992, including "Programming Without the GOTO" and *The Design of an Optimizing Compiler*. That is the person on the department page. Charles's search: UVA computer science Ph.D. in 1968, later taught at Virginia, now deceased.

OpenAlex keeps that career on a different author, `A5110134449`, display name William A. Wulf, 110 works. Saved at `tenure/OpenAlexData/A5110134449.json`. Alternate names there include W. A. Wulf and William Wulf. They do not include Bill Wulf, so the 1995 panel never joined this record. University of Virginia paper years on this author run from 1968 through 2012. 2019 is not among them.

The department page still coded Bill Wulf as an assistant in 2019 only. That rank is wrong for this career. The matched OpenAlex id is the wrong record of the right person. The right record would still fail the year overlap.

## Alan Batson

Source: [In Memoriam: Alan Batson, Father of Computing at UVA](https://archive.news.virginia.edu/content/memoriam-alan-batson-father-computing-uva/), 17 September 2020.

He joined the Virginia faculty in 1958, was the first computer science professor in the department in 1967, advised William Alan Wulf, chaired the department in 1996–1997, and taught until retirement in 1999. He was professor emeritus. He died on 29 August 2020.

OpenAlex id `A5091032997`, display name A. P. Batson, 29 works. University of Virginia paper years run from 1960 through 1998. Birmingham years are 1956, 1957, and 1959. The last paper year sits one year before the retirement the memorial describes. This is the right person, and the record is a real career, not a one-paper stub.

Department pages list him in 15 years from 2000 through 2019. Stored ranks: emeritus in 2000–2006, unknown in 2011–2017, and assistant in 2019 only. That single assistant year is the decision year. Assistant years counted: 1. Virginia's 2020 page has 74 people and he is not on it, so the outcome is attrition. He had been retired for twenty years. The 2019 assistant label is a bad parse of an emeritus listing.

The year check failed because the page years start in 2000 and the Virginia paper years end in 1998. A correct read of the pages would have kept him out of the assistant cohort before any OpenAlex year test.

## Ray Pettit

Screenshot: `screenshots/ray_pettit_A5051640768_linkedin_experience.png`

LinkedIn name: Raymond Pettit.

| Place | Role | Dates |
|---|---|---|
| University of Virginia | Associate Professor of Computer Science | Jul 2022 – present |
| University of Virginia | Assistant Professor of Computer Science | Aug 2018 – Jul 2022 |
| Abilene Christian University | Assistant Professor, then earlier faculty | Jan 2006 – Aug 2018 |
| Texas Tech | Ph.D., Computer Science | 2006 – 2015 |

The medium row matched `A5051640768`, display name R. H. Pettit, 19 works. Affiliations are Georgia Tech in the 1960s and 1970s, Lockheed in 1965, and California State University, Northridge in 1981 and 2002. Virginia is not on that record. The word "university" on the California State line is what counted as a university match. That is a different person.

The department pages split one person into two ids. `ray pettit` is assistant in 2019, 2020, and 2021, then gone, so the decision year is 2021 and the outcome is attrition. `raymond pettit` is a separate row: assistant in 2021 and 2022, associate in 2023 and 2024, high-confidence match to `A5008353242` (Raymond Pettit, 28 works), decision year 2022, outcome promotion. Both ids are in the resolved decision cohort. The nickname is an attrition in the peer figure, and the full name is a promotion.

Virginia has no 2018 snapshot, so the August 2018 start is missing. The page's associate rank appears in 2023, the year after LinkedIn's July 2022 promotion.

## Colleen Hansel

Screenshot: `screenshots/colleen_hansel_A5052090764_linkedin.png`

OpenAlex id `A5052090764`, Colleen M. Hansel, 227 works, with an ORCID. Pattern: `decision_before_first_affiliation_year`. The year check locked onto Boise State University. Harvard paper years are 2010, 2011, 2012, and 2013.

LinkedIn:

| Place | Role | Dates |
|---|---|---|
| Woods Hole Oceanographic Institution | Department Chair | Mar 2025 – present |
| Woods Hole Oceanographic Institution | Associate Scientist | Jun 2012 – Jun 2020 |
| Harvard University | Associate Professor | Jan 2011 – Jun 2012 |
| Harvard University | Assistant Professor | Jan 2007 – Jan 2011 |
| Stanford University | Ph.D., Biogeochemistry | Sep 1999 – Mar 2004 |

Department pages: assistant in 2006, 2007, 2008, and 2009. Decision year 2009, which is inside the LinkedIn assistant window. Harvard's 2010 file has 9 names and she is not one of them, so the outcome is attrition. The 2007–2009 files have about 120 names. The school list for Harvard includes whole-SEAS and old DEAS faculty pages, not only computer science. She is a biogeochemist.

The Harvard paper years start in 2010, one year after the decision year, so a corrected institution match would still be medium. The assistant job itself covers 2009. The attrition is the collapsed 2010 snapshot, not the June 2012 move to Woods Hole.

## Stephen Oney

Sources checked 3 Dec 2026:

- [Steve Oney](https://from.so/people/steve_oney/), personal page. Teaching list includes SI 106 from 2016 onward, and papers every year from 2009 through 2026.
- [UMSI directory](https://www.si.umich.edu/people/steve-oney). Current title: Associate Professor of Information, School of Information.
- Google Scholar `user=o75yGRIAAAAJ` returned a robot check, so it was not read.
- The salary URL returned the site homepage rather than his appointments, so no pay figures are used.

OpenAlex id `A5074283380`. Michigan paper years are only 2016 and 2017. Carnegie Mellon is 2009–2015. MIT is 2008. Pattern: `decision_after_last_affiliation_year`, last Michigan paper year 2017, decision year 2022.

Department pages, which for Michigan are the EECS faculty lists: assistant in 2019, 2020, 2021, and 2022, associate in 2023 and 2024. Decision year 2022. Outcome promotion, with the associate title on the 2023 page. Michigan files in this panel start in 2019, so 2016–2018 are not on the pages.

Same person, employed through the decision year, and the page records a promotion.

Google Scholar screenshot: `screenshots/stephen_oney_google_scholar.png`. The profile name is Steve Oney, verified at umich.edu. Visible papers continue after 2017, including 2018, 2019, 2020, 2021, 2023, and 2024.

The matched author `A5074283380` has 20 works and stops in 2017. A second OpenAlex author, `A5069296306`, is display name Steve Oney, 53 works, University of Michigan paper years 2016 through 2026. Those years cover 2019–2024. Alternate names on that record are Steve Oney and Oney, Steve, not Stephen, so the roster search never joined the two. Saved at `tenure/OpenAlexData/A5069296306.json`. The medium label is the short half of a split author. The longer record would have overlapped the page years.

University salary screenshots: `screenshots/stephen_oney_umsalary_summary.png` and `screenshots/stephen_oney_umsalary_appointments.png`. Every row is School of Information, Ann Arbor, 2015–2025.

| Year | Payroll title |
|---|---|
| 2015 | Asst Prof/Post Doc/Preside Fel |
| 2016–2021 | Asst Professor |
| 2022–2025 | Assoc Professor |

2022 is half time. The full-time rate stays on the associate line, and the estimated pay is half. The EECS page still says assistant in 2022 and associate in 2023, so the decision year is one year later than the payroll title. His appointment is in the School of Information. The EECS faculty list is where the scraper found the name.

## Duen Horng Chau

Screenshots: `screenshots/duen_chau_A5020153026_gatech_directory.png`, `screenshots/duen_chau_A5020153026_linkedin_header.png`, and `screenshots/duen_chau_A5020153026_linkedin_experience.png`.

The directory page is Duen Horng "Polo" Chau, Professor and Associate Chair in the School of Computational Science and Engineering. LinkedIn: assistant professor there from August 2012 through May 2018, associate professor of computing from May 2018 through August 2024, professor from August 2024. Ph.D. at Carnegie Mellon, 2007–2012.

OpenAlex id `A5020153026`, display name Duen Horng Chau, 288 works, with an ORCID. Georgia Tech paper years start in 2013 and run through 2026. Carnegie Mellon includes 2012. The medium row is the roster name Duen Chau, page year 2012 only, decision year 2012, attrition. 2012 does not overlap the Georgia Tech paper years, which is the one-year gap.

The next pages list Polo Chau, a different faculty id, assistant in 2013, 2014, and 2015, same OpenAlex id, match tier MULTI. MULTI is outside the resolved cohort, so only the 2012 nickname is in the figure, and it is scored as attrition. Georgia Tech's parsed headcount falls from 223 in 2015 to 72 in 2016, and neither name appears after 2015. The May 2018 promotion is not on the pages.

## Jérémie Dumas

Screenshot: `screenshots/jeremie_dumas_A5050779501_linkedin.png`

LinkedIn: postdoctoral researcher at New York University, February 2017 through May 2018. Before that, a Ph.D. student at Inria, September 2013 through February 2017. After that, nTopology, then Adobe. He describes the work as computer graphics and geometric modeling.

OpenAlex id `A5050779501`, display name Jérémie Dumas, 25 works, with an ORCID. New York University paper years are 2018, 2019, and 2023. The medium row is roster name Jeremie Dumas. The 2016 page rank is postdoc. The 2017 page rank is assistant. That one assistant year is the decision year, and the outcome is attrition. Assistant years counted: 1.

The person matches. The rank does not. LinkedIn calls the whole New York University spell a postdoc, and it ends in May 2018, which is the first New York University paper year. A corrected rank would have kept the 2017 row out of the assistant cohort.

## Zhou Yu

Screenshots: `screenshots/zhou_yu_A5108557359_linkedin_header.png` and `screenshots/zhou_yu_A5108557359_linkedin_experience.png`.

LinkedIn name: Zhou (Jo) Yu. Computer science professor at Columbia. Assistant professor January 2021 through December 2022, associate professor from January 2023. Ph.D. in computer science at Carnegie Mellon, 2011–2017.

The matched OpenAlex author is `A5108557359`, display name Yizhou Yu, 422 works. That is a different person. His record carries Illinois, then Xi'an Jiaotong and Hong Kong, and the Illinois pages have an assistant spell for Yizhou Yu in 2002–2004. The scorer accepted him for the roster name Zhou Yu because both names end in Yu, then treated a shared word such as "university" as the school match. Columbia is not on his record.

The right author is already on the Davis row: `A5101815945`, display name Zhou Yu, 223 works, last known institution Columbia. Columbia paper years are 2021 through 2026. Davis paper years are 2018 through 2021. Saved at `tenure/OpenAlexData/A5101815945.json`. Those Columbia years cover the Columbia page years 2021–2024, so this id would have been a high-confidence match.

Columbia pages: unknown in 2020, assistant in 2021 and 2022, associate in 2023 and 2024. Decision year 2022. Outcome promotion, with the associate title in 2023. That agrees with LinkedIn. Davis pages list Zhou Yu as assistant in 2017–2020 under the other OpenAlex id, high confidence.

The rest of the LinkedIn page is `screenshots/zhou_yu_linkedin_davis.png`. Assistant professor at Davis, July 2017 through December 2020, which is the page spell. Ph.D. student at Carnegie Mellon, August 2011 through May 2017. The Davis row is marked transferred to Columbia in 2021 and excluded from the metrics. The move was seen. The Columbia id did not inherit the Davis OpenAlex author, so the promotion is attached to Yizhou Yu.

## Amelia Read

Screenshots: `screenshots/amelia_read_A5043484008_linkedin_header.png` and `screenshots/amelia_read_A5043484008_linkedin_experience.png`.

LinkedIn: teaching assistant professor at Colorado School of Mines from August 2020, and a Ph.D. student there over the same dates. Earlier work is teaching at Western Washington and Olympic College, and database engineering at IBM. Stanford master's in database systems, 1988–1992.

The matched author is `A5043484008`, display name Amelia-Rose Read, 3 works, Bond University in 2015 only. The topics are psychology. Mines is not on the record. The last-name check accepted Amelia Read against Amelia-Rose Read.

Pages: unknown in 2020 and 2021, assistant in 2022 and 2023. Decision year 2023. Assistant years counted: 2. The 2024 Mines page has 33 people and she is not on it, so the outcome is attrition. LinkedIn still lists the teaching job as current. The title on LinkedIn is teaching assistant professor, and she is also a doctoral student, so the assistant rank puts a teaching-track student into the tenure cohort.

## Tadayoshi Kohno

Screenshots: `screenshots/tadayoshi_kohno_A5026130910_linkedin_header.png` and `screenshots/tadayoshi_kohno_A5026130910_linkedin_experience.png`.

LinkedIn: Ph.D. at UC San Diego, 2001–2006. Assistant professor at the University of Washington, July 2006 through September 2011, then associate, then professor. Georgetown from August 2025. UC San Diego on the profile is the doctorate, not a faculty job.

OpenAlex `A5026130910` agrees. Washington paper years run from 2006 through 2025, including 2008. UC San Diego paper years are 2002–2006 and 2009, with 2008 missing. The year check locked onto Wisconsin.

The medium row is the UC San Diego page in 2008 only, rank assistant, decision year 2008, attrition. That is two years after the doctorate and during the Washington assistant job. A separate page name, Yoshi Kohno, is full professor at UC San Diego in 2009 and unknown in 2010, match tier NONE, so it stays out of the cohort. The Washington pages list Tadayoshi Kohno from 2007 through 2024, rank unknown until full in 2023 and 2024, also NONE. The real assistant job never entered the figure. The one-year UC San Diego label did.

## Kenneth Nidiffer

Screenshots: `screenshots/kenneth_nidiffer_A5020825818_linkedin.png` and `screenshots/kenneth_nidiffer_A5020825818_search_summary.png`.

LinkedIn's own line is adjunct professor at George Mason, with no dates on that page. The search summary describes a long adjunct appointment. OpenAlex `A5020825818` is Kenneth E Nidiffer, 12 works. George Mason paper years are 2021, 2023, and 2026.

The page lists him once, in 2010, rank assistant. Decision year 2010, attrition. The assistant label is an adjunct. The paper years start eleven years later, which is why the match stayed medium.

## Sterling McLeod

Screenshots: `screenshots/sterling_mcleod_A5016521497_linkedin_header.png` and `screenshots/sterling_mcleod_A5016521497_linkedin_experience.png`.

LinkedIn: teaching assistant professor at NC State from July 2022, still current. Before that, lecturer at UNC Charlotte, August 2018 through August 2022, and a Ph.D. in computer science there, 2013–2019.

OpenAlex `A5016521497` is Sterling McLeod, 7 works, with an ORCID. The only affiliation years are UNC Charlotte in 2016, 2017, 2019, and 2020. NC State is not on the record. Charlotte shares the words North Carolina and university with the NC State slug, so the year check used the doctorate campus. Those years do not overlap 2022–2024.

Pages: assistant in 2022 and 2023, teaching professor in 2024. Decision year 2023. The outcome is attrition, and the off-tenure-track flag is yes, because 2024 is a teaching rank rather than associate or full. He is still in the teaching job. The two assistant labels put a teaching-track hire into the tenure cohort.
