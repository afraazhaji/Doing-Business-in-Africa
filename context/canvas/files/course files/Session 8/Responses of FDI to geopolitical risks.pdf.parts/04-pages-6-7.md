<!-- part 04 of 08, pages 6-7, from Responses of FDI to geopolitical risks.pdf -->

<!-- p.6 -->
A. Bussy and H. Zheng                                                                                                                    International Business Review 32 (2023) 102136


Table 1                                                                                             3.1.2. Geopolitical risk and uncertainty
Summary statistics.                                                                                     Geopolitical risk and uncertainty are measured by the GPR index of
  Panel A: Summary statistics of key variables                                                      Caldara and Iacoviello (2022). This index reflects the automated
                                                                                                    text–search frequency of articles related to geopolitical tensions in 11
  Variable          N         Mean            SD            Min         Median     Max
                                                                                                    leading international newspapers such as the New York Times, the
  FDI (Billion      3876      1.298            2.187        0           0.482          21.792       Financial Times, and the Wall Street Journal. The algorithm–generated
    USD)
  log(1 + FDI)      3876      5.951            1.957        0           6.180        9.989
                                                                                                    index is further audited by comparing it with a human–generated GPR
  GPR               3876      100.467         38.510        21.748      93.226     366.719          index, which depends on manual reading and coding of selected articles.
  log(GPR)          3876      4.544            0.363        3.080       4.535        5.905          The correlation coefficient of the algorithm–generated and human­
  Δlog(GPR)         3876      − 0.207         30.801        −           −          144.891          –generated indices is as high as 98%. The GPR index incorporates both
    (%)                                                     151.937     0.972
                                                                                                    threats and realizations of geopolitical events. Currently, a monthly GPR
  Panel B: Geopolitical risk by market                                                              index is available for 19 EMs, which is normalized to enable compara­
                                      log (GPR)                       △log (GPR) (%)                bility across markets.
  Market                N             Mean             SD             Mean             SD
                                                                                                    3.1.3. Governance
  Argentina             204           4.517            0.363          0.023            38.209
                                                                                                        Governance essentially concerns institutional quality. We obtain
  Brazil                204           4.605            0.274          − 0.125          29.187
  China                 204           4.615            0.258          0.073            17.838       country–level measures of governance from the Worldwide Governance
  Columbia              204           4.274            0.387          − 0.563          36.125       Indicators (WGI). Based on a variety of surveys, this dataset compiles the
  Hong Kong             204           4.524            0.334          0.202            25.356       perceptions of firms, institutions, experts, and households of the gov­
  Indonesia             204           4.215            0.379          − 0.602          35.169       ernment’s capacity to effectively formulate and implement good pol­
  India                 204           4.423            0.193          − 0.149          19.941
  Israel                204           4.463            0.196          − 0.313          18.612
                                                                                                    icies. There are six dimensions of governance in the WGI. Government
  South Korea           204           4.660            0.362          − 0.516          33.321       effectiveness captures the overall quality of public policy, policy’s inde­
  Mexico                204           4.694            0.221          0.213            21.780       pendence from political pressure, and the credibility of the govern­
  Malaysia              204           4.473            0.354          − 0.346          39.435       ment’s commitment to policies. Regulatory quality reflects the
  Philippines           204           4.598            0.326          − 0.414          30.663
                                                                                                    government’s capacity to formulate and implement regulations that
  Russia                204           4.627            0.270          − 0.028          23.685
  Saudi Arabia          204           4.617            0.264          − 0.373          23.838       permit and promote private sector development. Control of corruption
  Thailand              204           4.520            0.405          − 0.348          37.940       measures efforts dedicated to curbing the practice of trading public
  Turkey                204           4.754            0.327          − 0.016          28.484       power for private gain. Rule of law assesses the level of confidence in and
  Ukraine               204           4.738            0.600          0.295            35.942       abidance by the rules of society. Political Stability and Absence of
  Vietnam               204           4.620            0.299          − 0.389          35.373
  South Africa          204           4.394            0.326          − 0.558          39.323
                                                                                                    Violence/Terrorism estimates the reverse likelihood of politically moti­
                                                                                                    vated instability and violence, including terrorism, with a larger value
Panel A reports the summary statistics for foreign direct investment (FDI) and                      corresponding to greater peace. Voice and accountability quantifies the
GPR (perceptions of geopolitical risk and uncertainty) as well as their trans­
                                                                                                    extent of freedom of speech, the media, association, and elections. These
formation for 19 emerging markets (EMs) from 2003M1 to 2019M12. Panel B
                                                                                                    measures of governance from different perspectives offer important in­
summarizes log(GPR) and its first difference △log(GPR) for each EM.
                                                                                                    sights into governments’ capacity to come up with effective policy­
                                                                                                    making to address geopolitical risk and uncertainty. Given that they are
3. Data and methodology                                                                             highly correlated, we also aggregate these measures into a composite
                                                                                                    governance index to explore their overall role in shaping the effect of
3.1. Data source                                                                                    GPR on FDI.

   We consolidate multiple databases in this study. Appendix Table A.1                              3.1.4. Information gained from geographic, cultural, and commercial ties
presents the definition and data sources for each variable. We describe                                 MNCs from source markets that have closer geographic, cultural, and
them briefly below.                                                                                 commercial ties with destination markets face lower information bar­
                                                                                                    riers and should know more about the GPR in destination markets. We
3.1.1. FDI                                                                                          measure information by (i) geographic ties, denoted as Contiguitys,d, a
    We obtain monthly transaction–level FDI data from fDi Markets and                               dummy variable that equals 1 if the source and destination markets
aggregate them by destination, source, and industry. This dataset re­                               share common borders; (ii) cultural ties denoted as CommonLanguages,d,
cords real–time cross–border investments in building new subsidiaries                               which equals 1 respectively if the source and destination markets share
or expanding existing ones upon their announcement or opening. It                                   common languages; and (iii) commercial ties captured by Experiences,d,t,
tracks and verifies FDI from actual investors to the ultimate destination,                          which is the log of 1 plus the cumulative investment amount from the
regardless of the funding channels and investment strategies—e.g.,                                  source market to the destination market since 2003M1, as well as
through offshore markets for tax efficiency.                                                        Treatys,d,t, a dummy that equals 1 if the source and destination market
    We measure aggregate FDI flows in each destination, FDId,t, as total                            have established a bilateral investment treaty and 0 otherwise.
investments to destination market d in period t. Bilateral FDI, FDIs,d,t, is
the sum of all investments from source market s to destination market                               3.1.5. Technological characteristics
d in period t. Bilateral industry–level FDI, FDIs,d,i,t, is the investments                             Following the trade and macroeconomic literature, we obtain in­
from source market s to destination market d in industry i in period t. If                          dustry measures of technological characteristics, which are relatively
there is no investment record for a given specification, the value of FDI is                        stable over time and across countries (Ilyina & Samaniego, 2011;
set to zero. The logarithmic transformation of these FDI measures are                               Samaniego, 2010; Samaniego & Sun, 2015). Our key measure of tech­
our main dependent variables. We also check the robustness of our                                   nology is R&Di, the share of R&D expenditures in total capital expen­
estimation results using alternative measures of FDI. Our sample is from                            ditures for industry i. We also use AssetFixityi, the ratio of fixed assets to
2003M1, the earliest period available from this dataset, to 2019M12,
                                                                                                    total assets, which reflects the extent of investments in machinery and
just before the start of COVID–19. We focus on FDI in 19 EMs for which                              equipment that potentially embed technology (Samaniego & Sun, 2015).
GPR data are available (see Table 1).
                                                                                                    To check the importance of skilled labor, who possess knowledge about
                                                                                                    production and management, we also consider SkilledLabori, the total
                                                                                                    wage bill divided by the number of employees. This measure is higher

                                                                                                6

<!-- p.7 -->
A. Bussy and H. Zheng                                                                                                           International Business Review 32 (2023) 102136


when a larger proportion of employees are highly skilled. All these                      We conduct most of our analysis using country-level data because the
industry–level measures of technological characteristics are from                     GPR index is only available at country level. If firm-level theories are
Samaniego and Sun (2015).                                                             general enough to capture the investment patterns of all (or at least the
                                                                                      majority) of MNCs, aggregate FDI should respond to GPR in patterns
3.2. Summary statistics                                                               similar to firm-level FDI. By connecting firm-level theory with country-
                                                                                      level analysis, we test the generality of existing firm-level theories.
    Table 1 provides summary statistics of key variables for the full                 Nonetheless, we also check the robustness of our results using firm-level,
sample and each of the 19 EMs. During our sample period, in terms of                  industry-level, and bilateral FDI.
the average growth rate, the GPR increased the most in Ukraine (0.30%
per month or 3.54% per year) and decreased the most in Indonesia                      3.3.2. The role of governance
(0.60% per month or 7.22% per year). The GPR is the most volatile in                      To explore how good governance impacts the effect of GPR on FDI,
South Africa (standard deviation = 39.3%) and the most stable in China                we expand Eq. (1) to include the interaction between GPR and indicators
(standard deviation = 17.84%). Further examination of the time series                 of good governance:
reveals that GPR in China is relatively stable because of the sample                  yd,t = βlog(GPRd,t ) + γ 0 log(GPRd,t ) × Governanced,y + cd,y + ct + εd,t .        (3)
period before the 2018 US–China trade war. Table A.4 displays the
distribution of FDI from the five most important source countries for                 Here, the good governance indicator Governanced,y is a dummy variable
each destination country. The US is an important investor in most                     that equals 1 for relatively good governance (top quartile) in destination
destination markets; other top investors appear to be related                         market d in year y and 0 otherwise. Note that since our measure of
geographically or historically to the destination country. For example,               governance is at annual frequency, its direct impact on FDI is absorbed
Spain is an important investor in several Latin American countries. The               by destination-year fixed effects cd,y. The estimated coefficient on the
top five source countries account for 60% of all FDI flows on average                 interaction term, γ 0, captures the differential impact of GPR on FDI
across destinations, which suggests that the most important investing                 between destination markets with good and bad governance. If good
countries have considerable experience in dealing with investments in                 governance safeguards FDI from GPR (Hypothesis 2), the estimated
the destination market.                                                               γ 0 should be positive and statistically significant.

3.3. Methodology                                                                      3.3.3. The role of information
                                                                                         To understand how information affects MNCs’ response to GPR, we
3.3.1. Baseline model                                                                 delve into FDIs,d,t, the bilateral FDI from source market s to destination
    To evaluate how FDI responds to GPR in the destination market, we                 market d at period t, and estimate the following model:
estimate the following baseline model:
                                                                                      log(1 + FDIs,d,t ) = β1 log(GPRd,t ) + γ1 log(GPRd,t ) × Informations,d,t
yd,t = βlog(GPRd,t ) + cd,y + ct + εd,t .                                  (1)
                                                                                                          + δ1 Informations,d,t + cs,y + cd,y + cs,d + ct + εs,d,t .      (4)
The dependent variable yd,t refers to different measures of FDI flows to
                                                                                      The variable Information measures information flows between destina­
destination market d in period t. It takes the form log(1 + FDId,t) in the
                                                                                      tion market d and source market s, gained through geographical, cul­
main regressions, where FDId,t is the dollar amount of total FDI flows to
                                                                                      tural, and commercial ties. Stronger ties correspond to better
destination market d in period t. It also refers to log(FDId,t) and FDId,t, the
                                                                                      information about GPR. If better access to information drives MNCs to
average size and total number of FDI projects in various estimations,
                                                                                      cut their investment more aggressively in response to GPR, the coeffi­
respectively. The key explanatory variable, log(GPRd,t), is the logarith­
                                                                                      cient on the interaction term, γ 1, should be negative and statistically
mic geopolitical risk and uncertainty in destination market d in period t.
                                                                                      significant. Otherwise, γ1 should be positive. Note that on top of desti­
In light of Hypothesis 1, we expect the coefficient on log(GPRd,t), β, to be
                                                                                      nation–year fixed effects that capture the time–varying factors that
negative and statistically significant, which indicates that rising GPR
                                                                                      attract FDI to destination markets, we also include source–year fixed
discourages FDI.
                                                                                      effects cs,y to absorb time–varying source–specific factors that drive FDI,
     To control for economic and political factors that could potentially
                                                                                      such as low funding costs and weak business growth prospects in the
affect FDI that mostly vary at yearly frequency, we include destina­
                                                                                      source market. Again, time fixed effects are included to control for the
tion–year fixed effects cd,y. For example, if MNCs in the destination
                                                                                      global forces that drive FDI. We also control for source–destination fixed
market purchase or renew political risk insurance annually, its effects on
                                                                                      effects cs,d to incorporate the impact of various source–destination
FDI would be absorbed by cd,y. Such fixed effects also absorb constant
                                                                                      linkages such as geographic contiguity, common language, common
destination–specific characteristics such as natural resource endow­
                                                                                      colonial history, cultural linkages, etc. Thus, when information is
ment, culture, and institutions, which may affect FDI (Buckley et al.,
                                                                                      proxied for by geographic and cultural ties, its direct impact on FDI is
2007; Dunning, 2004). The allocation of FDI flows may also be driven by
                                                                                      absorbed by cs,d. The coefficient on Information (δ1) only needs to be
global factors such as international funding cost, global economic policy
                                                                                      reported when information is proxied for by bilateral investment treaties
uncertainty, liquidity, and risk. We control for the impact of time­
                                                                                      and commercial ties calculated by cumulative investment experience.
–varying global factors on FDI allocation by time fixed effects ct. Finally,
εd,t is the error term.
                                                                                      3.3.4. The role of technology
     In an attempt to check for the importance of geopolitical uncertainty
                                                                                          To evaluate how technological characteristics impact the effect of
relative to geopolitical risk, we further explore whether the effect of GPR
                                                                                      GPR, we dig further into bilateral industry–level FDI from source market
on FDI differs across destination markets with high versus low growth:
                                                                                      s to destination market d in industry i, FDIs,d,i,t, and estimate the
yd,t = βlog(GPRd,t ) + γlog(GPRd,t ) × Growthd,y + cd,y + ct + εd,t .      (2)        following:

Here, Growthd,y is a dummy that equals 1 if the economic growth in                    log(1 + FDIs,d,i,t ) = β2 log(GPRd,t ) + γ2 log(GPRd,t ) × Technologyi + cd,y
destination market d is in the top quartile, and 0 otherwise. If geopo­                                    + cs,y + cs,d,i + ci,t + εs,d,i,t .
litical risk dominates geopolitical uncertainty in driving the impact of                                                                                                  (5)
GPR on FDI (Hypothesis 1), the coefficient of the interaction term, γ,
should be positive and statistically significant. Note that the direct                Here, Technologyi is the technology intensity in industry i measured by
impact of Growthd,y on FDI is absorbed by cd,y.

                                                                                  7
