# Appropriability in Precision Agriculture

## Our approach

**Is Precision Agriculture patent-heavy or secrecy-heavy?** Our study is built on patent data, so we need to know which parts of PA are protected, and therefore visible, through patents. Secrecy leaves no trace in patent data: a firm with few patents may rely on secrecy, contracts or access control, or may simply not innovate in that area. For this reason **we do not infer secrecy from missing patents**. We build the answer from five pieces of evidence, each covering a part of the question the others cannot:

1. Literature study: what firms report about the effectiveness of patents and secrecy for each technology layer of PA.
2. Patents of the important players: whether the 26 players named in market reports patent in PA, and how widely.
3. Patent propensity over time: whether the two leaders patented more or less of their PA innovation as the sector grew.
4. Comparison with a similar sector: whether Precision Livestock Farming shows the same pattern.
5. Other protection mechanisms: what firms use where they do not patent.

## 1. How effective are patents and secrecy for PA's technologies?

Surveys of firms are the only evidence on secrecy that does not come from patent data, so they are the first part of our answer. PA combines technologies that are protected in different ways, so we divide it into three layers (machinery; guidance and sensing hardware; software, data and algorithms) and look at the industry closest to each.

A competitor can buy a machine and take it apart, so secrecy is hard to keep for machinery and patents are the natural protection. Guidance and sensing systems combine hardware with firmware and calibration that cannot be seen from outside. Software, algorithms and data can be kept internal or offered only through a platform, so they can be protected without patents.

The surveys confirm this divide:
- Machinery: **special purpose machinery, which includes agricultural machinery, is one of the few industries in which patents are rated at least as effective as secrecy** (48.8% vs 45.1% of product innovations; Cohen, Nelson & Walsh, 2000). In Europe, machinery has the smallest gap between trade secrets and patents among the industries relevant to PA: 61.2% vs 53.4% of innovating firms (7.8 points), against 14.1 points in electrical equipment, 17.0 in motor vehicles and 19.5 in computer, electronic and optical equipment (Wajsman & García-Valero, 2017).
- Guidance and sensing: **for navigation equipment, precision instruments and communications equipment, secrecy is rated far more effective than patents** (47–49% vs 26–29%).
- Software and data: for computers the two are close (44.2% vs 41.0%), but **software start-ups rank patents last** among their sources of competitive advantage (Graham et al., 2009).

Firm size also matters: 69% of US firms with more than USD 1 billion of sales rate patents as important, against 24% of firms below USD 10 million (Mezzanotti & Simcoe, 2022). The literature therefore indicates that **patents are an effective protection for PA's machinery and a weaker one for its guidance, sensing, software and data layers**. The next sections check whether PA's firms behave this way.

## 2. Do the important players patent?

We selected **26 important players from market reports, before looking at patent data**. If we had selected them from patents, every player would patent by construction and the firms relying on other mechanisms would be invisible. Each player is assigned to a layer according to what it sells, and we searched PATSTAT by applicant name for its PA patent families (priority years 2000–2022).

| Technology layer | Players | PA families | Median per player | Players with no PA family |
|---|---:|---:|---:|---:|
| Machinery | 6 | 1,536 | **265** | 0 |
| Guidance and sensing hardware | 10 | 244 | **24** | 0 |
| Software, data and algorithms | 10 | 112 | **2** | 4 |

**Patenting falls sharply from the machinery to the software layer: the median goes from 265 families to 24 and then to 2.** All six machinery makers have patented in PA since 2000–2001. In the software layer, four players hold no PA family and **one firm, Climate LLC (Bayer), holds 79 of the 112 families**, consistent with large firms engaging more with patents.

**The divide is not a matter of firm size**: small hardware specialists such as Ag Leader and Raven Industries hold 27 PA families each, against 10 or none for software firms of similar size such as Farmers Edge and CropX. The firms' patents therefore follow the same divide as the literature.

### How widely do they protect their patents?

Counting patents shows whether players patent, not how much they value their patents. **Filing the same invention in several countries is costly, so firms extend abroad the patents they value most** (Squicciarini, Dernis & Criscuolo, 2013). We count the patent offices of each family (excluding the PCT filing itself), on priority years 2012–2019 to leave time for later extensions.

**In every layer, the important players protect their PA patents more widely than the average PA family**: 2.5 offices on average for machinery, 3.6 for guidance and sensing and 5.0 for software and data, against 2.3 for all PA families, and more than 80% of their families are filed in the US, against 58%. The software figure comes mostly from Climate LLC (69 of the 96 families, 6.2 offices on average). **When the important players patent, they treat their patents as valuable assets.**

## 3. Are PA's leaders patenting more or less of what they develop?

Counting patents shows whether firms patent, not whether they patent a growing or shrinking part of their innovation. **Patent propensity, patent families relative to R&D expenditure, measures how much of the innovation effort a firm turns into patents.** If PA's leaders were moving towards secrecy as the sector becomes more digital, their propensity would fall.

We compute it for Deere and CNH Industrial, PA's two largest patentees and the only ones with long public R&D series. PA families with priority year *t* are divided by R&D of year *t − 1*, to allow for the time between research and filing. No firm discloses R&D on precision technology, so we prorate total R&D by the revenue share of the narrowest disclosed segment: Production & Precision Agriculture for Deere (estimated before 2019 from its 2019 ratio to Agriculture & Turf) and Agriculture for CNH Industrial. These segments also include conventional machinery, so **we read the propensity as a trend**, which is comparable because the same firms are followed with the same definition every year. We also track PA's share of each firm's patent families, which needs no R&D data.

| Firm, years | PA families per USD billion of segment R&D | PA share of the firm's families |
|---|---:|---:|
| Deere, 2013 → 2020 | 15 → 154 | 3.5% → 17.6% |
| CNH Industrial, 2014 → 2019 | 20 → 182 | 4.6% → 15.6% |

**The propensity of both leaders rose about tenfold, and PA's share of their patent families about fourfold.** For the propensity per dollar of precision R&D to have stayed constant, the share of segment R&D devoted to precision technology would have had to grow tenfold in six to seven years. More plausibly, **the leaders patented an increasing part of their precision technology: they are moving towards patents, not away from them.** CNH Industrial's drop in 2020 concerns its whole patent portfolio and is not interpreted.

## 4. Does the same pattern appear in Precision Livestock Farming?

**Criterion: PLF is close to PA both in market and in technology.** It serves the same customers (farms) and applies the same paradigm, sensing, data analysis and automated action, to animals instead of crops. The CPC classes confirm the technology overlap: outside their application classes, the two sectors share management software (G06Q), computing and AI (G06F, G06N) and image processing and recognition (G06T, G06V), and differ in the technologies tied to the object being managed (vehicle guidance and positioning in PA; animal identification, weighing and health informatics in PLF). In a sample of 30 PLF families, 26 of the 28 with an English title (93%) clearly concern sensing, data or robotics applied to farm animals.

We applied **the same check as in Section 2 to 21 PLF players** selected from market reports and assigned to the same three layers. Equipment makers hold a median of **24 PLF families**, led by the milking-robot makers DeLaval (167) and Lely (137); sensing specialists a median of **2**; and **none of the four software and data companies holds a PLF family**. Levels are lower than in PA because PLF is a smaller sector made of smaller firms, but **the pattern across layers is the same**. The divide between machinery and software is therefore typical of precision technologies in agriculture rather than specific to PA.

## 5. How the sector protects what it does not patent

Sections 2–4 show where patents are missing, but not what takes their place. Instead of inferring it, **we looked for direct evidence of the mechanisms firms use**: court cases, industry agreements and company filings, across the sector rather than for one firm.

- **Machinery and planting systems: patents, enforced in court.** Deere v. AGCO/Precision Planting and Deere v. Kinze and Ag Leader (planting systems), and AgJunction v. Raven Industries (guidance and control).
- **Embedded software and diagnostics: proprietary tools and dealer networks.** In the 2023 right-to-repair agreements, Deere, CNH Industrial, AGCO, Kubota and CLAAS (about 70% of US agricultural machinery sales) keep diagnostic tools under their control and have their intellectual property respected; the FTC sued Deere over dealer-only repair software in 2025.
- **Farm data: contracts and proprietary platforms.** The EU Code of Conduct on agricultural data sharing by contractual agreement, co-signed by the European machinery association (CEMA), and platforms such as John Deere Operations Center, FendtOne (AGCO) and CLAAS 365FarmNet.
- **Know-how: trade secrets alongside patents.** Deere and CNH Industrial report protecting their intellectual property through patents, trade secrets and confidentiality agreements together.

**Patents are used and defended for machinery; for software, diagnostics and data, the sector relies on control of access and on contracts.**

## Conclusion - Paragraph

We find that **Precision Agriculture is patent-heavy on the side of the machinery makers, and increasingly so, while much of its software and data layer escapes patent data**.
We started from survey evidence, which points this way: **agricultural machinery is one of the few industries in which patents are rated at least as effective as secrecy** (48.8% vs 45.1% of innovations; Cohen, Nelson & Walsh, 2000), and in Europe machinery firms use trade secrets only slightly more often than patents (61.2% vs 53.4%; EUIPO, 2017), whereas **for navigation equipment and precision instruments secrecy is rated far more effective** (about 48% vs 27%), and software start-ups rank patents last (Graham et al., 2009).

We then checked the patent portfolios of the 26 important players named in market reports and **found the same divide**: the six machinery manufacturers hold 1,536 PA patent families (median 265), the ten guidance and sensing specialists 244 (median 24), and the ten software and data companies 112 (median 2), with four of them holding none and most of the rest held by a single firm, Climate LLC, part of Bayer. **The divide is not a matter of firm size**: small hardware specialists such as Ag Leader and Raven Industries hold 27 PA families each, against 10 or none for software firms of similar size such as Farmers Edge and CropX.
When the important players patent, **they protect widely**: their PA families are filed in 2.5 to 5 offices on average, against 2.3 for all PA families, and more than 80% of them in the US.

Counting patents shows whether firms patent, not whether they patent more or less of what they develop; for this we used patent propensity, patent families per dollar of R&D, which measures how much of the innovation effort a firm turns into patents. If PA's leaders were shifting towards secrecy as the sector becomes more digital, their propensity would fall. We observe the opposite: Deere's and CNH Industrial's PA families per dollar of segment R&D **rose about tenfold** between 2013 and 2019–2020, and PA's share of their patent families from about 4% to 16–18%, so the leaders are **moving towards patents**, not away from them.

Applying the same check to a similar sector, **Precision Livestock Farming**, we find **the same pattern**: its milking-robot makers patent heavily (DeLaval 167 families, Lely 137), its sensing specialists little (median 2), and none of its software and data companies holds a patent family. Finally, we looked for what replaces patents where they are missing: manufacturers enforce their planting and guidance patents in court, while **software, diagnostics and farm data are controlled through proprietary tools, dealer networks and contracts**, as shown by the right-to-repair agreements of five major manufacturers and the industry's code of conduct on data sharing. **What patent data cannot see is therefore the software, data and analytics layer of PA**, the farm-management platforms, prescription maps and image analytics that market reports count among the sector's important players: patent counts describe PA's machinery well and its digital services poorly.
