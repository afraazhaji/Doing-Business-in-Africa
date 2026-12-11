<!-- part 05 of 08, pages 8-9, from Responses of FDI to geopolitical risks.pdf -->

<!-- p.8 -->
A. Bussy and H. Zheng                                                                                                                International Business Review 32 (2023) 102136


Table 2
Baseline results on the impact of GPR on FDI.
                              (1)                   (2)                   (3)                       (4)                 (5)                 (6)                     (7)
  Estimator                   OLS                                                                                       PPML                Tobit                   OLS

  Dependent variable          log (1 + FDI)         log (1 + N)                     FDI             log (FDI)           FDI                 log (1 + FDI)           log (1 + FDI)
                                                                          log(1 +       )
                                                                                     N

  log(GPR)                    − 0.258               − 0.057               − 0.192                   − 0.219             − 0.222             − 0.260                 − 0.190
                              (0.000)               (0.044)               (0.000)                   (0.004)             (0.000)             (0.000)                 (0.001)
  log(GPR) × Growth                                                                                                                                                 − 0.014
                                                                                                                                                                    (0.937)
  Constant                    7.122                 2.684                 4.553                     7.150               8.803               6.096                   4.607
                              (0.000)               (0.000)               (0.000)                   (0.000)             (0.000)             (0.000)                 (0.000)
  Adjusted R2                 0.603                 0.858                 0.277                     0.550                                                           0.214
  Observations                3876                  3876                  3876                      3737                3876                3876                    3816

                                                                                                                                                                 FDI
FDI is the total dollar amount of foreign direct investment, GPR is the perception of geopolitical risk and uncertainty, N is the number of investment projects, and is
                                                                                                                                                                   N
the average project size in destination market d at period t (subscript abstracted). Growth is a dummy that equals 1 if the destination’s 5-year moving average of GDP
growth is in the top quartile and 0 otherwise. Columns 1–4 and 7 use ordinary least square (OLS), column 5 uses Poisson pseudo maximum likelihood (PPML), and
column 6 uses Tobit with a lower bound of 0. All regressions include destination, time, and destination × year fixed effects. p–values associated with standard errors
clustered by destination are shown in parentheses.



R&D and various technological characteristics introduced in Section                         affect FDI, such as political risk and macroeconomic risk. Thus our
3.1.5. We follow the common practice in the literature to adopt such                        finding implies that the text-based GPR index contains new information
industry-specific measures, because the relative technology intensity is                    that is not incorporated by traditional risk measures but relevant for
stable across different countries and over time (see, for example, Ilyina                   MNCs’ FDI decisions.
& Samaniego, 2011; Nunn, 2007; Rajan & Zingales, 1998; Samaniego,
2010).9 The variation in technology intensity across industries facilitates                 4.1.2. Extensive and intensive margins of FDI
identification      of technology’s        impact:   We     can    compare                     Let Nd,t be the number of FDI projects in destination market d at
technology-intensive FDI (akin to the treatment group) with                                                   FDI
                                                                                            period t, and Nd,td,t the average project size. We can decompose FDI into
technology-light FDI (akin to the control group) during periods of
                                                                                            the number of FDI projects and the average project size such that
relatively high versus low GPR.                                                                                 FDI
    If technology intensity increases the resilience of FDI to GPR (Hy­                     FDId,t = Nd,t × Nd,td,t , which can be transformed into log(FDId,t ) = log(Nd,t )
                                                                                                  FDI                                                                         FDI
pothesis 4), the coefficient on the interaction term, γ2, should be positive                +log( Nd,td,t ) and implies that log(1 + FDId,t ) ≈ log(1 + Nd,t ) + log(1 + Nd,td,t ).
and statistically significant. Other than destination–year and source–­                     We now turn to examining whether the extensive margin of FDI
year fixed effects, we further control for source–destination–industry
                                                                                            measured by log(1 + Nd,t) or the intensive margin measured by log(1 +
fixed effects, cs,d,i, to account for the idiosyncratic comparative advan­
                                                                                            FDId,t
tage in each industry for either the source market, destination market, or                   Nd,t ) is driving the negative response of FDI to GPR.
the source–destination pair. The industry–time fixed effects, ci,t, capture                      The results in columns 2 and 3 of Table 2 show that both the
the role of industrial cycles and also the direct effect of technology in­                  extensive and intensive margins of FDI decline significantly in response
tensity on FDI. The inclusion of industry × time, source × year, desti­                     to GPR (β = − 0.057, p = 0.044 for the extensive margin; β = − 0.192,
nation × year, and source × destination × industry fixed effects rules out                  p < 0.01 for the intensive margin). FDI falls more aggressively at the
most potentially confounding factors.                                                       intensive than at the extensive margin in response to GPR: For a one-
                                                                                            standard-deviation shock (0.363) to log(GPR), the intensive margin de­
4. Empirical results                                                                        clines by 7.0%—more than triple that of the extensive margin (2.1%).
                                                                                            The sum of the coefficients of log(GPR) in columns 2 and 3 is 0.249,
4.1. Response of FDI to GPR                                                                 which is very similar to that in column 1. A simple accounting exercise
                                                                                            suggests that the extensive and intensive margins contribute 23.1% ( =
4.1.1. Baseline result                                                                         2.1%                    7%
                                                                                             2.1%+7%) and 76.9% ( = 2.1%+7%) of the FDI response to GPR, respectively.
    Table 2 reports the baseline result that summarizes the impact of                       These results provide additional support to Hypothesis 1.
rising GPR on FDI. Based on ordinary least square (OLS) estimation of
Eq. (1), we show in column 1 that the coefficient on log(GPR) is negative                   4.1.3. Dealing with zero observations
and statistically significant (β = − 0.258, p = 0.000). This suggests that                     Using log(1 + FDI) as the dependent variable allows us to tackle
FDI to a destination market falls as the GPR there increases, which                         scenarios in which there is no FDI to a destination market at a given
supports Hypothesis 1. In particular, for a one-standard-deviation shock                    point in time, which is common in the literature (Head & Mayer, 2014).
(0.363) to log(GPR) (GPR increases by 36.3%), FDI drops by 9.4%.10                          However, the zeros may simply be missing observations that are
Note that we have controlled for destination × year fixed effects, which                    wrongly recorded as 0, which leads to inconsistent estimation. By
absorb annually varying destination-specific factors that could possibly                    replacing the dependent variable with log(FDI) to treat all zero obser­
                                                                                            vations as missing, we find similar evidence that rising GPR discourages
                                                                                            FDI, as indicated by the negative and statistically significant coefficient
  9
    This practice differs from that of Castellani, Jimenez, and Zanfei (2013),              on log(GPR) (β = − 0.219, p = 0.004) in column 4 of Table 2.
Castellani and Lavoratori (2020), who focus on FDI projects whose main                         The presence of heteroskedasticity in log–linearized models and zero
business activities are labeled by the data vendor as R&D. In these papers, all
R&D FDI are treated as if their R&D intensity were similar across
projects/MNCs.
 10
    This is calculated as the multiplier of the coefficient on log(GPR) in column
1 of Table 2, − 0.258, and the shock to log(GPR), 0.363.

                                                                                        8

<!-- p.9 -->
A. Bussy and H. Zheng                                                                                                                         International Business Review 32 (2023) 102136


Table 3
The safeguarding role of governance.
                                                (1)                 (2)                 (3)                        (4)                (5)                   (6)                   (7)
  Dependent variable                            log (1 + FDI)

  log(GPR)                                      − 0.287             − 0.293             − 0.315                    − 0.302            − 0.288               − 0.242               − 0.302
                                                (0.000)             (0.000)             (0.000)                    (0.000)            (0.000)               (0.001)               (0.000)
  log(GPR) × GovEffectiveness                   0.124
                                                (0.031)
  log(GPR) × RegulatoryQuality                                      0.157
                                                                    (0.043)
  log(GPR) × CorruptionControl                                                          0.273
                                                                                        (0.066)
  log(GPR) × RuleLaw                                                                                               0.184
                                                                                                                   (0.061)
  log(GPR) × PoliticalStability                                                                                                       0.090
                                                                                                                                      (0.320)
  log(GPR) × Accountability                                                                                                                                 − 0.059
                                                                                                                                                            (0.522)
  log(GPR) × GovernanceIndex                                                                                                                                                      0.186
                                                                                                                                                                                  (0.019)
               2
  Adjusted R                                    0.603               0.603               0.603                      0.603              0.603                 0.603                 0.603
  Observations                                  3876                3876                3876                       3876               3876                  3876                  3876

This table reports how different measures of governance shape the impact of geopolitical risk on FDI. FDI is the total dollar amount of FDI and GPR is the perception of
geopolitical risk and uncertainty in destination market d in period t (subscript abstracted). The dummy variables GovEffectiveness, PoliticalStability, RegulatoryQuality,
CorruptionControl, RuleLaw, Accountability, and GovernanceIndex equal 1 if their corresponding values are in the top quartile and 0 otherwise. GovernanceIndex is an
index calculated as the average of the six governance indices in columns 1–6. All regressions include destination, time, and destination × year fixed effects. p–values
associated with standard errors clustered by destination are shown in parentheses.


Table 4                                                                                           Table 5
The role of information channeled through close ties.                                             The role of technology.
                                  (1)         (2)         (3)       (4)       (5)                                                (1)             (2)              (3)            (4)
                                  log (1 + FDI)                                                     Dependent variable           log (1 + FDI)

  log(GPR)                        − 0.020     − 0.016     − 0.013   0.016     − 0.000               log(GPR)                     − 0.005         − 0.007          − 0.003        − 0.006
                                  (0.020)     (0.078)     (0.148)   (0.163)   (0.985)                                            (0.029)         (0.003)          (0.217)        (0.020)
  log(GPR) × Contiguity                       − 0.082                                               log(GPR) × DR&D                              0.011
                                              (0.030)                                                                                            (0.006)
  log(GPR)                                                − 0.061                                   log(GPR) × DAssetFixity                                       − 0.010
    × CommonLanguage                                                                                                                                              (0.016)
                                                          (0.030)                                   log(GPR) × DSkilledLabor                                                     − 0.005
  log(GPR) × Experience                                             − 0.009                                                                                                      (0.380)
                                                                                                               2
                                                                    (0.007)                         Adjusted R                   0.159           0.159            0.159          0.159
  log(GPR) × Treaty                                                           − 0.050               Observations                 1148,928        1148,928         1148,928       1148,928
                                                                              (0.004)
  Experience                                                        0.129                         This table summarizes how the effect of GPR on FDI varies across industries with
                                                                    (0.000)                       different technology characteristics. FDI is the dollar amount of foreign direct
  Treaty                                                                      0.242               investment from source market s to destination market d in industry i at period t
                                                                              (0.004)             (subscript abstracted), and GPR is the perception of geopolitical risk and un­
  Constant                        0.539       0.557       0.556     0.015     0.443               certainty in destination market d in period t. The dummy variables DR&D, DAs­
                                  (0.000)     (0.000)     (0.000)   (0.780)   (0.000)             setFixity and DSkilledLabor equal 1, respectively, if asset fixity and skilled labor are in
               2
  Adjusted R                      0.455       0.454       0.454     0.459     0.455               the top quartile and 0 otherwise. Due to the availability of technology data, only
  Observations                    245,004     239,088     239,088   245,004   245,004
                                                                                                  manufacturing industries are included. All regressions include destina­
This table reports how information gained through close ties between source and                   tion–source pair × industry, industry × time, destination × year, and source
destination markets affects the impact of GPR on FDI. Here FDI is the dollar                      × year fixed effects. p–values associated with standard errors clustered by des­
amount of foreign direct investment from source market s to destination market                    tination–source pair are shown in parentheses.
d in period t (subscript abstracted) and GPR is the perception of geopolitical risk
and uncertainty in destination market d in period t. The dummy variables                          discourages FDI (β = − 0.222, p = 0.000). We also apply a Tobit esti­
Contiguity and CommonLanguage equal 1 if source and destination markets share                     mator and show in column 6 of Table 2 that our baseline result remains
common borders and common languages, respectively. Experience is the log of 1
                                                                                                  robust.11
plus cumulative FDI from source market s to destination market d up to period t.
Treaty is a dummy that equals to 1 if source and destination markets have a
bilateral investment treaty. All regressions include destination × source, time,
source × year, and destination × year fixed effects. The coefficients of static
variables—Contiguity and CommonLanguage—are absorbed by fixed effects.
P–values associated with standard errors clustered by destination–source pair                      11
                                                                                                      In addition, we conduct a battery of other robustness checks using different
are shown in parentheses.
                                                                                                  model specifications and estimation techniques, controlling for additional
                                                                                                  variables including various risk measures and macroeconomic shocks and
observations could lead to a biased estimation of the coefficients of in­                         applying FDI aggregated at different levels. Our finding that GPR has a negative
terest. To simultaneously deal with these two issues, we employ the                               effect on FDI remains robust. We further show that the effect of GPR on FDI is
Poisson pseudo maximum likelihood estimator from Silva and Tenreyro                               more pronounced when GPR is high and volatile; this is consistent with Pástor
(2006) and repeat our analysis. The result in column 5 of Table 2 yields a                        and Veronesi (2013), who show that investors demand higher risk premiums
similar finding, whereby rising GPR in the destination market                                     when they face greater uncertainty. These results (not reported) are available
                                                                                                  upon request.

                                                                                              9
