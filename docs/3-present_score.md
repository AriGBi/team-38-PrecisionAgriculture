# Step 3 — Measuring the present value of firms’ patent portfolios

The Present Score measures the **Ability to Execute** of firms in Precision Agriculture through their established patent portfolios. For John Deere, the question is which firms have accumulated a meaningful position in the sector through the scale of their patenting, the technological influence of their inventions, their ability to obtain grants, and the markets in which they seek protection. We retain the four dimensions of the course framework—**Volume, Influence, Success and Globalization**—and adapt the indicators and weights to the findings of Steps 1 and 2.

## 1. Portfolio window and firms compared

The unit of analysis is the **DOCDB patent family**. Grouping applications into families lets us count a related set of filings as one invention for Volume while still using the individual applications to measure grants and geographic reach. The sector dataset contains **5,181 families** with priority years from 2000 to 2022. The Present Score uses the **1,636 families with priority years from 2010 to 2017**.

The window balances two considerations. It includes the sector’s take-off around 2013 and allows time for grants and citations to accumulate. The observed sector grant rate was approximately **70–73% through 2016**, **68% in 2017** and **62% in 2018**. We use that decline as evidence that including later cohorts would increase the risk of comparing portfolios at different stages of maturity. The grant flag alone cannot establish how many applications are still pending. For citations, we also check the observation window separately at family level.

Applicant names come from Step 2. We group selected applicants under the corporate groups used for the current competitive analysis, including, for example, Monsanto and The Climate Corporation under Bayer and Raven under CNH. The mapping applies retrospectively to the portfolio window, so the score describes the historical inventions attributed to the groups Deere would evaluate today. This is a portfolio attribution convention. PATSTAT does not establish the transfer of every individual asset, which matters in cases such as the attribution of relevant Trimble families to AGCO.

A firm qualifies with at least **seven distinct families** in the scoring window. John Deere is the reference client and Iteris is excluded from the ranking because it exited the agricultural business. The threshold gives **17 firms**, comprising **13 incumbents and four diversifying entrants**. A threshold of five would add nine firms with only five or six families, while a threshold of ten would leave twelve firms and two diversifying entrants. Seven preserves a broader comparison while limiting cases where one or two families dominate the portfolio averages. No firm classified as a new entrant reaches the threshold. This defines the coverage of the Present Score and leaves those firms’ execution unassessed here.

## 2. The six indicators

| Dimension | Indicator | Weight | What it contributes |
|---|---|---:|---|
| Volume | Share of sector families | 15% | The scale of the firm’s accumulated patent portfolio in Precision Agriculture |
| Influence | Normalized external forward citations | 20% | The extent to which other inventors build on the firm’s inventions |
| Influence | Share of blocking families | 10% | The frequency with which the firm’s inventions appear as particularly relevant prior art in later examination |
| Influence | Technological scope | 10% | The diversity and distance of the technological fields combined within the firm’s families |
| Success | Mean family grant share | 20% | The observed grant performance of the applications in the portfolio |
| Globalization | Mean number of PEST markets reached | 25% | The extent to which the firm seeks protection in markets relevant to the sector |

### Volume — Scale of the portfolio

For firm \(f\), Volume is the number of its distinct families in the window divided by **all 1,636 sector families in that window**. The denominator includes families from smaller firms, universities and individuals, so the indicator measures the firm’s footprint in the sector rather than its share of the ranked sample.

$$
\mathrm{Volume}_f = \frac{\#\text{ distinct families of firm }f\text{ in 2010–2017}}{1{,}636}.
$$

Scale matters because it captures accumulated activity and gives context to the other indicators. Its weight is limited to 15% because the competitive landscape is concentrated and patent counts capture the machinery layer more readily than some software and data activities identified in Step 1.

### Influence — Technological impact, relevance as prior art and scope

**External forward citations.** We count the distinct other families that cite each focal family within **five years of its first publication**, using the first publication year of the citing family to date the link. Citations within the same family and between families that share an owner are excluded. A family without a complete five-year observation window has a missing citation value, while a family with a complete window and zero qualifying citations contributes a zero.

Citation practices vary across technologies and years. For each family we therefore divide its count by the mean for sector families with the same **CPC subclass and priority year**. A usable cohort must have at least **five observed families** and a positive mean. For families with several usable subclasses, we average the subclass-specific ratios. When none is usable, we use the priority-year benchmark. The firm-level indicator is the mean of its available normalized family values. This makes the comparison less sensitive to differences in citation intensity across fields and cohorts.

**Blocking families.** We count distinct external citing families linked by an **X or I** citation category. A focal family qualifies if its count is positive and at least the **90th percentile of its priority-year cohort**. The threshold can include ties, so the realized fraction need not be exactly 10%. In the saved run, **204 of 1,636** families qualify. This indicator uses the available X/I links after ownership filtering. The five-year cutoff used for ordinary forward citations is specific to that indicator. The firm-level measure is the share of its families that qualify.

The indicator captures a specific type of influence. A document cited in a search report as particularly relevant prior art can constrain the claims available to a later applicant. That is meaningful in a sector where firms actively enforce patents, though an X/I citation alone does not establish infringement, bargaining power or a licensing opportunity. In this run, Yanmar has the highest blocking-family share, **49%**, despite having normalized forward citations close to the cohort benchmark. The two measures capture related aspects of technological influence.

**Technological scope.** Precision Agriculture combines agricultural machinery with technologies such as guidance, sensing, vehicle control and computing. Counting CPC subclasses treats all pairs as equally different. We therefore use **Rao–Stirling diversity**, which accounts for the breadth, balance and technological distance of a family’s classifications.

$$
\mathrm{Scope}^{RS}_i = \sum_{j\ne k} d_{jk}\,p_{ij}p_{ik},
$$

where \(p_{ij}\) is the share of family \(i\)’s detailed codes in subclass \(j\). Distances are **\(1/3\)** for different subclasses within the same CPC class, **\(2/3\)** for different classes within the same section and **\(1\)** across sections. With two equally represented codes, A01B and A01C yield a scope of about **0.17**, while A01B and G05D yield **0.50**. A simple subclass count would give both families a value of two.

We exclude section Y tags and use comparable IPC subclasses when usable CPC codes are missing. The IPC fallback limits systematic loss of coverage for portfolios filed mainly in Japan. We normalize the resulting scope by **priority year** and average it across each firm’s families. The index measures diversity in the observed classifications. The CPC hierarchy is a practical approximation of technological distance, which is why the notebook tests alternative distance schedules.

### Success — Grant performance

For each family, we calculate the fraction of its eligible applications recorded as granted. The calculation includes national and regional filings and excludes **WO/PCT applications** and **kind T translations**. We then take the mean of the family-level fractions for each firm.

$$
\mathrm{Success}_f =
\operatorname{mean}_{i\in f}
\left(
\frac{\#\text{ granted eligible applications in family }i}
{\#\text{ eligible applications in family }i}
\right).
$$

The family-level calculation gives each invention equal weight in the firm average. This matters because a family filed in many offices would otherwise dominate Success as well as contributing to Globalization. We keep the worldwide grant measure because an EPO-only measure would leave out parts of portfolios concentrated in other offices. Grant practices and filing strategies still vary by office. The office-adjusted version is therefore used as a robustness check and has a **Spearman rank correlation of 0.93** with the headline Success measure.

### Globalization — Protection sought in relevant markets

For each family, we count the distinct Step 2 PEST markets in which it has an eligible filing: **United States, Canada, European Union, Brazil, China and Japan**. An EP filing or a filing in an EU member state counts toward the EU once. WO/PCT filings and kind T translations are excluded. A family with no filing in these six markets scores zero. The firm indicator is the mean market count per family and can range from **zero to six**.

Seeking protection across markets requires resources and provides a signal of where firms expect their inventions to matter commercially. Using the PEST markets ties the measure to the geography of the competitive analysis. The measure captures **filing reach**. A market counted here does not necessarily have a granted or enforceable right, and filing choices also reflect where a firm operates and sells.

## 3. Why these indicators and weights

We screened additional measures for **coverage across the 17 firms**, **variation across firms** (coefficient of variation of at least 0.10), **distinctiveness from the base indicator in their own dimension** (Spearman correlation below 0.80), and **relevance to patent value in this sector**. For example, inventor-weighted volume and breakthrough families were close to their respective base indicators, EPO-only measures had uneven coverage, and grant lag was ambiguous to interpret. Blocking families and distance-based technological scope were the two refinements retained.

Some overlap remains. The rank correlation is **0.75** between forward citations and blocking families, and **0.82** between blocking families and Globalization. We therefore interpret the score as a weighted portfolio profile whose indicators can move together. The robustness analysis checks whether the ranking changes when blocking or individual dimensions are removed.

The weights put **40% on Influence**, reflecting the role of technological impact and the convergence of machinery with control, sensing and data. **Globalization receives 25%** because geographic protection matters in the markets identified in the PEST analysis. **Success receives 20%**, recognizing the value of obtaining grants while allowing for differences across offices. **Volume receives 15%**, giving scale a role without making it the primary determinant of position. These are sector-informed choices. Equal dimensions and alternative priorities are evaluated alongside the headline weights.

## 4. From the indicators to the Present Score

The six indicators use different units and have different spreads. Our headline method is **weighted Reciprocal Rank Fusion (RRF)**. For each indicator, we rank the 17 firms in descending order and give tied firms the same best rank for that tie. We then calculate:

$$
\mathrm{PresentScore}_f =
100\sum_{k=1}^{6} w_k
\frac{N+1}{N+r_{f,k}},
\qquad N=17,
$$

where \(w_k\) is the weight of indicator \(k\) and \(r_{f,k}\) is the firm’s rank on that indicator. A firm ranked first on all six indicators would score **100**. The result is a **relative score within the ranked group**. Dimension scores use the same formula with the weights rescaled within each dimension.

We also compute a weighted mean of the indicators expressed relative to the average firm. That version preserves the magnitude of gaps. RRF uses rank positions, which limits how much an exceptional raw value on one indicator can compensate for lower positions elsewhere. This is consequential in our data. The two methods agree at **Spearman 0.89**, but CNH moves from **2nd under the weighted mean to 6th under RRF**, while Topcon moves from **6th to 2nd** and Autonomous Solutions from **8th to 3rd**. The headline choice gives consistent performance across indicators more weight in the ranking than a very large lead on portfolio size alone.

## 5. Results, robustness and interpretation

The table reports the full ranking of the 17 firms eligible for the Present Score. Family counts refer to the **2010–2017 priority-year window**. The score is the weighted Reciprocal Rank Fusion of the six indicators and expresses each firm’s position relative to the other firms in the ranking.

| Rank | Firm | Entry group | Families in the window | Present Score |
|---:|---|---|---:|---:|
| 1 | Bayer | Incumbent | 62 | 86.2 |
| 2 | Topcon | Incumbent | 8 | 85.7 |
| 3 | Autonomous Solutions | Diversifying entrant | 36 | 81.1 |
| 4 | Kubota | Incumbent | 140 | 77.4 |
| 5 | Yanmar | Incumbent | 41 | 77.3 |
| 6 | CNH | Incumbent | 141 | 76.4 |
| 7 | BASF | Incumbent | 16 | 75.7 |
| 8 | Kinze Manufacturing | Incumbent | 8 | 75.5 |
| 9 | AGCO | Incumbent | 105 | 74.4 |
| 10 | CLAAS | Incumbent | 24 | 70.1 |
| 11 | IBM | Diversifying entrant | 7 | 69.6 |
| 12 | Ag Leader Technology | Incumbent | 12 | 66.6 |
| 13 | Tokyo Keiki | Diversifying entrant | 10 | 66.1 |
| 14 | AMVAC | Diversifying entrant | 9 | 65.3 |
| 15 | Iseki | Incumbent | 33 | 60.9 |
| 16 | Bosch | Incumbent | 13 | 59.6 |
| 17 | Amazonen Werke H Dreyer | Incumbent | 8 | 57.1 |

**The leading firms reach the top through different portfolio profiles.** Bayer ranks first overall, with strong Influence and Globalization. Topcon is second with eight families, supported by high scores on Influence, Success and Globalization. Autonomous Solutions is third overall and the highest-ranked diversifying entrant. Kubota, CNH and AGCO hold the three largest portfolios and rank fourth, sixth and ninth, respectively. Yanmar ranks fifth with 41 families and the highest observed share of blocking families.

**The full ranking also reveals strengths that the overall score can obscure.** BASF ranks seventh overall and first on Globalization. Kinze ranks eighth and has a high Influence score based on eight families. IBM leads on Success and places eleventh overall. Tokyo Keiki ranks first on distance-based technological scope and thirteenth overall. These cases are useful when the Present Score is used to compare firms with different technological and commercial profiles.

**The overall ranking is fairly stable, with meaningful uncertainty around some individual positions.** The headline RRF ranking has a Spearman correlation of **0.97** with both the equal-dimension specification and the specification using the four base indicators. Increasing the weight of Volume to 40% reduces agreement to **0.89**. Alternative Rao–Stirling distance schedules produce correlations of **0.97–1.00** with the headline ranking. Across all tested weighting and aggregation schemes, Bayer ranks between **1st and 4th**, Topcon between **1st and 9th**, and Kinze between **2nd and 10th**. The number of observations also matters within each indicator. AMVAC’s normalized citation score, for example, is based on **three of its nine families** with a complete citation window.

The Present Score provides the **vertical axis of the Magic Quadrant**. For John Deere, the overall position summarizes the observed strength of each established patent portfolio. The dimension scores explain what drives that position, and the family counts and robustness results show how much confidence to place in exact rank differences. Capabilities protected through secrecy or embodied primarily in software, data or operational know-how are only partially visible in this evidence.