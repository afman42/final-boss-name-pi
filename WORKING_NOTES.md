# Naming working notes

Scores are subjective design estimates, 1–10, in the judge's priority order:
C1 = boss-name suitability and 1–3-word format; C2 = spoken epic weight;
C3 = memorability; C4 = final-encounter scale/menace; C5 = freshness.
Originality here means independently drafted, not a verified global uniqueness claim.

| Candidate | C1 | C2 | C3 | C4 | C5 | Silent spoken audition |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Grist Messiah | 10 | 10 | 9 | 10 | 9 | GRIST muh-SIGH-uh: crushing opening, sweeping title; a savior that reduces worlds to grist. |
| Saint Guillotine | 10 | 9 | 10 | 9 | 9 | SAYNT GILL-uh-teen: ceremonial, lethal, instantly repeatable. |
| The Mercy Engine | 10 | 9 | 9 | 10 | 8 | thuh MER-see EN-jin: industrial scale and unsettling benevolence. |
| Knellwright | 10 | 8 | 9 | 8 | 8 | NELL-rite: compact death-bell maker; smaller implied scale. |
| Korrusk | 10 | 8 | 8 | 8 | 9 | KOR-rusk: heavy consonants, but little implied identity. |
| Gallows Regent | 10 | 9 | 8 | 9 | 8 | GAL-ohz REE-jent: imposing authority; more familiar dark-fantasy vocabulary. |
| Cradle Tyrant | 10 | 8 | 9 | 9 | 9 | KRAY-dul TIE-runt: disturbing origin-world ruler; gentler first word. |
| Throat Cathedral | 9 | 9 | 9 | 9 | 10 | THROHT kuh-THEE-drul: vast living horror; risks reading as a location. |

Selection: **Grist Messiah**. It wins the highest-priority differentiator,
spoken weight, while retaining a clear boss title, menace, and an unusual pairing.
Its clipped, grinding first word sets up the expansive second word. The name
suggests cosmic consumption disguised as salvation without needing exposition.

Implementation: fixed UTF-8 text, standard library only, MAKEFUN_OUTPUT_DIR
with /output fallback, one entry.txt without a newline. Draft the writer first,
then refine the assertion failure path and reassert the length before writing.
