# Appropriability: is Precision Agriculture patent-heavy or secrecy-heavy?

## Question and approach

Do innovators in Precision Agriculture (PA) capture the returns from innovation mainly through patents, or through other mechanisms such as trade secrets, lead time and complementary assets?

Secrecy leaves no trace in patent data, so the answer cannot come from a single indicator. It is built in two ways:

- **Relatively.** "Patent-heavy" only has meaning with respect to a reference. PA is compared with **Precision Livestock Farming (PLF)**, the application of the same paradigm (sensing, data analysis and automated action in agricultural production) to farm animals instead of crops (Berckmans, 2017), and with the benchmark of all patents.
- **By triangulation.** Four complementary questions are answered in sequence, each one addressing what the previous one leaves open: *how much* PA patents, *how* it uses its patents, *what* it patents, and *how* it protects what it does not patent.

The analysis combines PATSTAT patent families (2000–2022), R&D data from company filings, firm disclosures and appropriability surveys.

## PA and PLF: two comparable sectors

PLF applies the same paradigm as PA (sensing, data analysis and automated action in agricultural production) to animals instead of crops. PLF shares with PA the characteristics that the literature identifies as the main drivers of the choice between patents and secrecy (Levin et al., 1987; Cohen, Nelson & Walsh, 2000):

- **Same nature of innovation.** Both are machinery sectors: mechanical engineering accounts for 64% of PA and 56% of PLF patents, against 23% for all patents, and "other special machines" alone covers about 55% of each sector. In both, innovation is largely **embodied in physical equipment**, and instruments have a similar weight (19% and 21%).
- **Same life-cycle stage.** Both sectors grow much faster than the patent system as a whole and take off in the same decade, PA from about 2013 and PLF from about 2016. Over 2014–2022 they grow at similar rates (13.9% and 12.3% per year).

The two sectors differ in who innovates. PA is **more company-driven** (62% of patents filed by firms, against 48% in PLF) and **more concentrated**: its five leading firms (Deere, Kubota, CNH Industrial, AGCO, CLAAS) hold 28% of patents (HHI 207), while PLF's leaders (DeLaval, Lely, BouMatic, GEA) hold 15% (HHI 74). PA is led by large, diversified machinery groups with strong **complementary assets**, such as dealer and service networks and data platforms. These assets matter for appropriability, since they allow firms to capture value without relying only on patents (Teece, 1986).

## Findings

### 1. How much does PA patent? Less than PLF 
Patent propensity measures how many patent families a firm files per unit of R&D expenditure (Scherer, 1983; Arundel & Kabla, 1998). Two versions are computed for each firm *i*:

$$
\text{Overall propensity}_i = \frac{\text{patent families of firm } i \text{ per year}}{\text{total R\&D of firm } i \text{ per year (€ million)}}
$$

$$
\text{Sector propensity}_i = \frac{\text{PA (or PLF) patent families of firm } i \text{ per year}}{\text{R\&D of firm } i \text{ per year (€ million)} \times \text{segment share of revenue}_i}
$$

Patent families are counted over priority years 2017–2022 and R&D over 2016–2021 (one-year lag; Hall, Griliches & Hausman, 1986); both are annual averages. The pooled value of a sector sums families and segment R&D over its firms:

$$
\text{Pooled sector propensity} = \frac{\sum_i \text{sector patent families}_i \text{ per year}}{\sum_i \text{segment R\&D}_i \text{ per year}}
$$

Results:

| Sector | Firm | Overall propensity | Sector propensity |
|---|---|---|---|
| PA | Deere | 0.34 | 0.05 |
| PA | CNH Industrial | 0.45 | 0.13 |
| PLF | Lely | 0.71 | 0.12 |
| PLF | GEA | 0.44* | 0.02 |
| PLF | Nedap | 0.33* | 0.20 |
| **PA** | **Pooled** | | **0.08** |
| **PLF** | **Pooled** | | **0.10** |

*Patent families per year per € million of R&D per year, 2017–2022. \*For GEA and Nedap, livestock is only a small part of the group (13–15% and about 20% of revenue), so their overall propensity mainly reflects their other businesses; only their sector propensity is informative.*


- **PLF firms file about 1.3 times more sector patents per euro of R&D than PA firms**, and the result holds when GEA or Nedap are excluded from the sample (PLF/PA = 1.7 and 1.1).
- **The cleanest comparison confirms it.** Lely, the only pure livestock player, for which no allocation of R&D is needed, files 0.71 patent families per € million of R&D: about **twice Deere** and **60% more than CNH Industrial**, even though the two PA leaders spend 25–40 times more on R&D.
- PLF's patenting may be further supported by its veterinary-diagnostics component (about 14% of its patents), a field in which patents are rated more effective than secrecy (Cohen, Nelson & Walsh, 2000).

**PA's leading firms convert R&D into patents less intensively than livestock-technology firms.**

### 2. Do the patents PA files matter? Yes: they are few, but strongly protected

Filing, extending and maintaining patents is costly: where patents matter, firms invest in them, extending protection to several countries and pursuing applications until grant (Harhoff, Scherer & Vopel, 2003; Squicciarini, Dernis & Criscuolo, 2013).

Both sectors invest in their patents more than the average patentee: their international filing, number of offices and grant rate are all above the benchmark of all patents. About half of recent PLF patents (51% in 2018–2022, against 23% in PA) are filed only in China, mostly by universities and public research institutes responding to national incentives, and are rarely extended abroad; they are excluded from the comparison, since they lower international indicators regardless of firms' strategies.

| | PA | PLF |
|---|---|---|
| Patent offices per family, 2012–2017 | 2.7 | 2.2 |
| Patent offices per family, 2018–2022 | 2.6 | 1.8 |
| Grant rate, 2012–2017 | 84% | 69% |
| Share with an international (PCT) application, 2018–2022 | 38% | 36% |

- **PA patents are protected in more countries** in both periods, and the gap widens over time.
- **PA patents are granted more often** (84% vs 69%). Both differences are statistically significant (p < 0.001).
- International (PCT) filing is similar in the two sectors.

**Together with finding 1: PA firms file fewer patents per euro of R&D, but invest more in each of them. They patent selectively.**

### 3. What does PA patent? Mainly technology embedded in machinery

Finding 2 shows that PA firms patent selectively: they do not patent everything, but what they patent they protect strongly. The next question is *which* innovations they choose to patent, and which they leave out.

Not all innovations can be protected in the same way (Levin et al., 1987; Cohen, Nelson & Walsh, 2000; Arundel, 2001):
- **Technology embedded in a machine**, such as an auto-steering system mounted on a tractor, can be inspected and copied by anyone who buys the machine. Secrecy does not work, so firms **patent** it.
- **Software and data**, such as the algorithm that decides how much fertiliser to apply or the platform storing a farm's yield data, run on the firm's own systems and are not visible to competitors. Firms can keep them **secret**; software is also only partly patentable in Europe (Art. 52 EPC).

If PA relies on patents for hardware and on secrecy for software and data, its patents should be concentrated on technology embedded in machinery, and its software patenting should not keep pace with its digital investment.

**How it is measured.** Each patent is assigned to one of three technology layers, based on its classification codes:

| Layer | What it contains | Examples in PA |
|---|---|---|
| **Control & sensing** | sensors, measurement, positioning, control, communication | auto-steering, GPS positioning, soil sensors |
| **Data & software** | computing, artificial intelligence, management IT, image analysis | farm management software, yield data analysis |
| **Mechanical only** | none of the above | ploughs, sprayer booms |

**Results.**

| Share of patents, 2018–2022 | PA | PLF |
|---|---|---|
| Control & sensing | ≈ 40% | ≈ 20% |
| Data & software | 29% | 39% |

- **PA patents mainly the digital technology built into its machines.** Control and sensing account for about 40% of PA patents, twice the share in PLF. This is the innovation that competitors could copy from the product, for which patents are the effective protection.
- **PA's leaders concentrate on the same technologies.** The five leading firms file 38% of PA's control and sensing patents, against 27% of its mechanical patents.
- **Digital investment grows, software patents do not.** If PA firms protected their digital innovation mainly through patents, their software and data patents should grow together with their investment in digital technology. They do not. The share of software and data patents in PA rises until about 2020 (from 13% in 2000–2011 to 29% in 2018–2022) and then **stops growing**, while PA's leading firms keep expanding their digital activities.This is visible, for example, in their acquisitions of digital-technology companies: Blue River Technology (computer vision and machine learning, USD 305 million, 2017) and Bear Flag Robotics (autonomous driving, USD 250 million, 2021) by Deere, and Raven Industries (precision-agriculture technology, USD 2.1 billion, 2021) by CNH Industrial, described by the firm as part of its digital transformation strategy. A growing part of PA's digital innovation is therefore not reflected in patents.

**PA patents what competitors could copy from its machines, while its software patenting does not keep pace with its digital investment.** Patent data alone cannot say whether this software is kept secret or simply not developed: finding 4 answers with evidence from outside the patent system.

### 4. How is the rest protected? Access control, contracts, secrecy and complementary assets

Patent data show what is *not* patented; firm disclosures, legal cases and surveys show how it is protected.

- **Patents are one mechanism among several.** Deere relies on a combination of patents, trademarks, copyrights, trade secret laws and confidentiality agreements, states that none of its businesses depends on any single patent or group of patents, relies heavily on its trademarks, and lists trade secret theft among its intellectual property risks (10-K, 2021). CNH Industrial reports owning patents, trade secrets, licences and trademarks, and describes its trademarks as integral to its business (20-F, 2021).
- **Proprietary software is protected by restricting access.** In January 2025 the US Federal Trade Commission sued Deere, alleging that its fully functional diagnostic and calibration software was available only to authorised dealers, so that some repairs could only be performed by them. In 2026 Deere agreed to provide the same repair resources, including software, to farmers and independent repairers for ten years. Deere's machines contain substantial proprietary software, protected by **controlling access**, not by patenting, and its value was captured through the **dealer network**, a complementary asset.
- **Farm data are protected by contracts and secrecy.** The EU Code of Conduct on agricultural data sharing (2018), promoted by farmers' associations and the agricultural machinery industry, regulates access to farm data by contractual agreement and acknowledges that many agribusinesses treat these data as confidential. Trade secrets are the main legal instrument for protecting data shared between firms in the agri-food sector (Radauer, Searle & Bader, 2023).
- **Survey evidence points the same way.** For the industries underlying PA, US R&D labs rate patents and secrecy similarly effective for special-purpose machinery, but secrecy far more effective for navigation, instruments and communications, the technologies of PA's digital layer (Cohen, Nelson & Walsh, 2000). For process innovations, secrecy is rated more effective than patents in almost all industries. A recent US survey confirms that trade secrets are generally viewed as more important than patents (Mezzanotti & Simcoe, 2022).

| Industry (Cohen, Nelson & Walsh, 2000) | Relevant for | Secrecy effective (%) | Patents effective (%) |
|---|---|---|---|
| Special purpose machinery | PA and PLF machinery | 45 | 49 |
| Search / navigational equipment | PA guidance and positioning | 49 | 29 |
| Precision instruments | Sensors | 47 | 26 |
| Communications equipment | Connectivity | 47 | 26 |
| Computers | Data & software | 44 | 41 |
| Medical equipment | PLF diagnostics | 51 | 55 |

*Share of product innovations for which each mechanism is considered effective (US R&D labs, 1994).*

**PA's software and data are not missing from its innovation: they are protected outside the patent system.**

## Conclusion

**Precision Agriculture is not patent-heavy. It follows a hybrid appropriability regime, in which patents protect innovation embedded in machinery, while software and data are protected through access control, contracts and trade secrets, and returns are captured through complementary assets.**

The four findings build on each other:

1. PA's leading firms **patent less per euro of R&D** than livestock-technology firms: Lely files twice as many patents per euro of R&D as Deere.
2. The patents they do file are **protected more strongly**: in more countries and more often granted. Patents matter to PA, but they are used **selectively**.
3. They patent mainly **control and sensing technology built into their machines**, the innovation that competitors could copy from the product; software and data patents stop growing just as digital investment accelerates.
4. Their software and data are protected **outside the patent system**: by restricting access to proprietary software, by contracts and confidentiality on farm data, and by the dealer and service networks through which value is captured.

This regime fits the structure of the sector. PA is led by a few large machinery groups whose dealer networks, brands and data platforms allow them to appropriate the returns from innovation without patenting all of it (Teece, 1986). As the software and data layer grows in importance, the weight of non-patent mechanisms in PA is likely to increase.

## Limitations

- Secrecy cannot be observed directly: it is inferred from what is not patented and from qualitative evidence.
- Patent propensity is based on five firms with public R&D data, with R&D attributed to segments by revenue shares. DeLaval and BouMatic, two leading PLF patentees, do not disclose R&D.
- Survey evidence refers to US firms and broad industries.

## References

- Arundel, A. (2001). The relative effectiveness of patents and secrecy for appropriation. *Research Policy*, 30(4), 611–624.
- Arundel, A., & Kabla, I. (1998). What percentage of innovations are patented? Empirical estimates for European firms. *Research Policy*, 27(2), 127–141.
- Berckmans, D. (2017). General introduction to precision livestock farming. *Animal Frontiers*, 7(1), 6–11.
- CNH Industrial N.V. Form 20-F and 10-K (2016–2021). U.S. Securities and Exchange Commission.
- Cohen, W. M., Nelson, R. R., & Walsh, J. P. (2000). *Protecting their intellectual assets: Appropriability conditions and why U.S. manufacturing firms patent (or not)*. NBER Working Paper No. 7552.
- Deere & Company. Form 10-K (fiscal years 2016–2021). U.S. Securities and Exchange Commission.
- EU Code of Conduct on agricultural data sharing by contractual agreement (2018). Copa-Cogeca, CEMA et al.
- Federal Trade Commission (2025). FTC, states sue Deere & Company to protect farmers from unfair corporate tactics, high repair costs. Press release, 15 January 2025.
- Federal Trade Commission (2026). FTC, states secure settlement with Deere & Company advancing farmers' right to repair. Press release.
- Fuglie, K. (2016). The growing role of the private sector in agricultural research and development world-wide. *Global Food Security*, 10, 29–38.
- GEA Group AG. Annual reports (2016–2021); Lely, annual results (2016–2021); Nedap N.V., annual reports and figures (2016–2021).
- Hall, B. H., Griliches, Z., & Hausman, J. A. (1986). Patents and R&D: Is there a lag? *International Economic Review*, 27(2), 265–283.
- Harhoff, D., Scherer, F. M., & Vopel, K. (2003). Citations, family size, opposition and the value of patent rights. *Research Policy*, 32(8), 1343–1363.
- Levin, R. C., Klevorick, A. K., Nelson, R. R., & Winter, S. G. (1987). Appropriating the returns from industrial research and development. *Brookings Papers on Economic Activity*, 1987(3), 783–831.
- Mezzanotti, F., & Simcoe, T. (2022). *Innovation and appropriability: Revisiting the role of intellectual property*. CES Working Paper 22-09, U.S. Census Bureau.
- Radauer, A., Searle, N., & Bader, M. A. (2023). The possibilities and limits of trade secrets to protect data shared between firms in agricultural and food sectors. *World Patent Information*, 73, 102183.
- Scherer, F. M. (1983). The propensity to patent. *International Journal of Industrial Organization*, 1(1), 107–128.
- Squicciarini, M., Dernis, H., & Criscuolo, C. (2013). *Measuring patent quality: Indicators of technological and economic value*. OECD STI Working Papers, 2013/03.
- Teece, D. J. (1986). Profiting from technological innovation. *Research Policy*, 15(6), 285–305.
