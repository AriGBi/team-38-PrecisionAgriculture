# Future score: how we measure which firms will lead Precision Agriculture tomorrow

**Sector:** Precision Agriculture · **Client:** John Deere · **Notebook:** `Step4_future_score_PA_FINAL.ipynb` · **Appendix:** `Step4_appendix_signal_map.ipynb`

## 1. The question

Step 3 measured each firm's **ability to execute**: the strength of its portfolio today (the vertical axis of the quadrant). Strength today does not guarantee leadership tomorrow, especially in a sector that is changing as fast as Precision Agriculture. Agricultural machinery remains at the core, but digital technologies are being added to the machines: the share of the sector's families with at least one digital CPC subclass (autonomy, artificial intelligence, computer vision, data management, wireless, Internet of Things) roughly doubles between 2012 and 2022, from about 24% to about 50% (Step 1).

The **future score** is the horizontal axis, the **completeness of vision**: which firms are positioned to win tomorrow, read from their newest filings (priority years 2020–2022). The difficulty is that the value of a new invention is not visible when it is published: citations, licences and products come years later. We therefore need signals that are visible today and that, in the past, have anticipated what happened next.

## 2. The idea: who bets on an invention

Two actors hold information about a new invention early, and reveal it through costly actions.

**The firm that owns it.** It knows the product, the customers and its own plans. Protecting an invention in many countries costs tens of thousands of euros, so a firm does it only for inventions it believes in. A costly action is a credible signal (Harhoff, Scherer & Vopel, 2003).

**The rest of the sector.** Competitors do not know the firm's plans, but they see the published invention and decide whether to build on it. A citation from another firm in the first two years after publication is an early, independent validation (Trajtenberg, 1990).

**A firm has vision when it bets on its inventions and the sector follows it.** The future score measures both sides with one signal each.

| Signal | What it measures | How |
|---|---|---|
| **IP potential** | the firm's bet: the quality of its newest inventions | share of the firm's 2020–2022 families that model A places in the top 20% of the sector |
| **Early recognition** | the sector's validation: the firm's momentum | share of the firm's recent families cited by other firms within two years of publication more than 80% of the families published in the same year |

The two signals are almost unrelated across firms. They look at the same firm from two independent sides.

## 3. Model A: which new families will become valuable

IP potential rests on a classifier that predicts, from what is visible at publication, whether a family will become valuable.

**What "valuable" means.** For each family, three outcomes over the 3 years after its priority date:

- **forward citations** from other firms: impact on later inventions;
- **blocking citations**: citations of category X or I, meaning an examiner used the family against a later applicant, so the family restricts competitors;
- **markets reached**: protection where the machines are sold.

Each outcome is turned into a percentile within the priority year, so that citation habits and filing routes that change over time do not bias the comparison. The three are averaged, and the top 20% of each year are labelled valuable. The three outcomes have equal weight because they describe three sides that matter to the client, and the evidence gives no reason to rank one above the others.

**What the model sees.** 17 ingredients of the family at its first publication, from PATSTAT and from the literature (Han et al., 2022; Ragot, 2024):

- **team:** inventors, applicants, academic owners, inventor experience;
- **protection:** family size and the PCT route;
- **technology:** backward citations, originality, new combinations of CPC groups (Fleming, 2001; Verhoeven et al., 2016), breadth, pages, claim scope;
- **digital:** whether the family has a digital CPC subclass, the ingredient through which the sector's shift towards digital technologies enters the score.

Six further ingredients were left out because they **do not differentiate in this sector**:

- **Citations to scientific literature** are absent in 95% of the families: Precision Agriculture is an engineering sector whose inventions build on earlier patents, not on science.
- **Five indicators of missing data** are almost always zero.

Without them the model is simpler and its precision on the test families is unchanged.

**How it is tested.** The split is by time, as an analyst would face it:

| Families | Years | Use |
|---|---|---|
| training | 2008–2015 | the model learns |
| test | 2016–2019 | four classifiers compared |
| newest | 2020–2022 | scored |

The test years fall after the take-off of digital technologies in the sector, so a model that works on them generalises across this change. Valuable families are one in five, so accuracy is meaningless and the metric is average precision. The best classifier (an SVM) reaches **0.454 on the test families, against 0.20 for a random ranking and 0.42 for the strongest single indicator, family size**.

**The digital ingredient captures real value.** Digital families become valuable about twice as often as the others (29% against 12%). A natural objection is that digital fields simply cite more. We recomputed the target comparing each family only with families of the same year *and* the same CPC class, as in the OECD patent quality indicators. Digital families remain valuable about twice as often (27% against 15%).

## 4. How the two signals were chosen

The two signals were not chosen by intuition. They are the survivors of a systematic selection among **thirteen candidate signals**, each with a reason from the literature and an outcome it should anticipate:

- presence in the technological frontier;
- new combinations of CPC groups;
- protection of frontier inventions;
- continuity on the frontier;
- growth of inventors;
- followed pioneering;
- integration into machinery;
- system inventions;
- influence in the frontier;
- learning from outside the sector;
- new technical terms in the claims;
- IP potential;
- early recognition.

**Selection on past dates.** Every candidate was computed at past dates with only the data visible then, and compared with what each firm did in the following four years. A candidate was kept only if it anticipated its outcome better than a naive baseline: **volume**, the number of recent families of the firm. A signal that does not beat simply counting patents is not worth adding.

**Protection against luck.** With thirteen signals, several outcomes and 7–14 firms per date, some pairs will look good by chance. In the appendix we shuffled the signals across firms 200 times and counted how many signal–outcome pairs looked stable each time:

| | Stable pairs |
|---|---|
| real data | **13** |
| shuffled data, on average | 4.8 |
| shuffled data, 95th percentile | 9 |

Part of the map is therefore real, and the pairs that survive are those that chance almost never produces.

**What survived.** IP potential is the strongest and most stable signal of value: it anticipates the share of valuable families in both periods and is never produced by chance. Early recognition is the only signal that adds something different: it anticipates which firms will grow. The other candidates either repeat IP potential (they measure, in another way, how widely a firm protects its inventions) or do not hold in both periods.

## 5. Combining the signals: equal weights, for sector reasons

The two signals are combined by **Reciprocal Rank Fusion** (Cormack, Clarke & Büttcher, 2009), the same method as the present score of Step 3. RRF combines rankings, not raw values, so a signal measured on a different scale cannot dominate the other.

The weights are equal, and the reason comes from the sector.

- **Agricultural machines are sold in a few large markets.** An invention matters to John Deere if it is protected where the machines are sold. Acquired, it gives usable rights; owned by a competitor, it blocks. IP potential measures this side.
- **The sector is moving towards digital technologies and autonomy, and digital firms are bought early.** John Deere bought Blue River in 2017 and Bear Flag Robotics in 2021; CNH bought Raven in 2021. Being followed early by other firms signals who sets the direction and is gaining momentum, and timing matters. Early recognition measures this side.
- **For an acquisition or a partnership both are needed.** Valuable inventions without momentum are a portfolio rather than a future; momentum without valuable inventions is a bet. Neither dominates.

The data agree: on the past dates of 2012–2014, giving more weight to either signal does not improve the score.

## 6. Would the score have seen it coming? Validation at past dates

The whole score was recomputed at seven past dates (2012–2018), as an analyst would have computed it then:

- only the families already published by that date;
- model A retrained on older families only, without the families being scored;
- only the citations published by that date.

It was then compared with what each firm actually did in the next four years.

- **Selection period (2012–2014):** used to choose.
- **Evaluation period (2015–2018):** used to judge, without changing the choices.

**Results** (Spearman rank correlation across firms; score against volume):

| What happened next | Future score | Volume |
|---|---|---|
| share of valuable families, 2015–2018 | **0.58** | 0.23 |
| share of valuable families, 2018 | **0.78** | 0.35 |
| share of highly cited families, 2015–2018 | 0.23 | 0.21 |

**What this shows.** On the share of valuable families, the future score ranks the firms far better than counting their patents. It identifies which firms will produce the better inventions, which is the question of the horizontal axis.

**What it does not claim.** Volume is better at anticipating how many valuable families a firm will file and how much it will grow: a firm with many patents today will have many tomorrow. This is expected and acceptable, because **size is already on the vertical axis**. The horizontal axis is meant to add what size does not tell.

The two signals divide the work:

- **IP potential** anticipates quality: the shares of valuable and highly cited families.
- **Early recognition** anticipates momentum: growth and the number of valuable families.

Together they give a score that is positive on every outcome.

## 7. Robustness checks

Every alternative that could have improved the method was tested in the appendix with the same validation and not adopted, because it did not improve the score on both periods.

| Alternative | Result |
|---|---|
| Different weights for the two signals | equal weights are the best on 2012–2014 |
| Target normalised by technology as well as by year | 5.5% of the families change label; the same signals pass |
| Firm-level digital share; filing momentum (Step 3) | not stable, or working in reverse |
| Continuity on the frontier, adjusted for firm size | does not hold in the evaluation period |
| New CPC combinations (Q3) | essentially a measure of breadth (correlation 0.81) |
| Scientific publications of the firms (OpenAlex) | anticipate the share of valuable families but worsen the score on the other outcomes; they could not be validated on innovation that is not patented |

That the method resists these alternatives is part of the evidence that it is not a lucky combination.

## 8. Firms without enough evidence

A share computed on very few families is not reliable: with four families, a single family moves it by 25 points. Firms with **fewer than five families in 2020–2022** therefore get no future score and are not placed on the quadrant: their recent patent evidence is insufficient. Four firms of Step 3 are in this situation: Autonomous Solutions, Tokyo Keiki, AMVAC and Amazonen.

They are shown separately, in a grey band, and checked one by one in Step 6. As context, in the historical sample firms that slowed down in this way rarely filed a valuable family in the following four years (7% against 77% of the other firms). This describes the sample, not the future of any single firm.

## 9. From the score to the quadrant

The quadrant crosses the present score (Step 3, vertical) with the future score (horizontal); the medians split the plane.

| Quadrant | Today | Tomorrow | Meaning for John Deere |
|---|---|---|---|
| **Leaders** | strong | strong | the benchmark competitors |
| **Challengers** | strong | weak | strong portfolios with weaker signals on the future: possible partners |
| **Visionaries** | weak | strong | the most interesting firms: an acquisition target if not a large group, a partner otherwise |
| **Niche players** | weak | weak | to monitor |

A robustness count shows, for each firm, how many variants of the score keep it in the same quadrant. A position that changes with a small variant is read with caution.

## 10. Limits, stated openly

- **Patents only.** The score sees only innovation that firms patent; software, data and services that are not patented are not measured.
- **Small samples at past dates.** With 7–14 firms per date, correlations are indicative; only the larger differences are distinguishable from chance.
- **2018 is not an untouched test.** It is the last cutoff of a retrospective evaluation: it also appears in the appendix checks, and its outcome window overlaps the earlier ones.
- **Data of today.** CPC codes and firm groups are those of today's PATSTAT, slightly richer than what an analyst could see at the time.
- **Sector-wide thresholds.** They disadvantage families first filed in China and Korea; this matters little for the quadrant firms, which file mostly in Europe, Japan and the US.

## 11. Why the method is convincing

1. **It rests on a theory.** Costly signals by the owner and independent validation by the sector are established ideas in the economics of innovation.
2. **It was tested as a forecast.** The score was recomputed at past dates with only the data visible then, and judged on what actually happened next.
3. **It beats a naive baseline** on what the horizontal axis is about, the quality of a firm's future inventions.
4. **It is protected against luck.** The two signals were selected among thirteen, and the selection was compared with what chance produces.
5. **It is anchored in the sector.** The weights follow from how Precision Agriculture works, the digital shift enters the model, and ingredients that do not matter in this sector are left out.
6. **It is honest about what it cannot do.** Growth is left to the vertical axis, firms without evidence are not given a score, and every alternative tested is reported.

## References

- Cormack, G. V., Clarke, C. L. A., & Büttcher, S. (2009). Reciprocal rank fusion outperforms Condorcet and individual rank learning methods. *SIGIR '09*, 758–759.
- Fleming, L. (2001). Recombinant uncertainty in technological search. *Management Science*, 47(1), 117–132.
- Han, X., Zhang, Y., Yuan, Y., & Wang, X. (2022). *PLOS ONE*, 17(12), e0278523.
- Harhoff, D., Scherer, F. M., & Vopel, K. (2003). Citations, family size, opposition and the value of patent rights. *Research Policy*, 32(8), 1343–1363.
- Ragot, S. (2024). Claim-scope measures.
- Squicciarini, M., Dernis, H., & Criscuolo, C. (2013). Measuring patent quality: indicators of technological and economic value. *OECD Science, Technology and Industry Working Papers*, 2013/03.
- Trajtenberg, M. (1990). A penny for your quotes: patent citations and the value of innovations. *RAND Journal of Economics*, 21(1), 172–187.
- Verhoeven, D., Bakker, J., & Veugelers, R. (2016). Measuring technological novelty with patent-based indicators. *Research Policy*, 45(3), 707–723.