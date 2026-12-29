# Resource Related Challenges in India's Power Sector

## The Transition from Coal to Solar Energy and Storage

Sujan Ram Tabjul, Hochschule Magdeburg-Stendal, September 2026

# Abbreviations, Figures and Tables

| Abbreviation | Meaning                                            |
|--------------|----------------------------------------------------|
| ALMM         | Approved List of Models and Manufacturers          |
| BESS         | Battery energy storage system                      |
| BU           | Billion units (billion kWh)                        |
| CEA          | Central Electricity Authority                      |
| CIL          | Coal India Limited                                 |
| DISCOM       | Electricity distribution company                   |
| FGD          | Flue gas desulphurisation                          |
| GW / GWh     | Gigawatt / gigawatt-hour                           |
| MNRE         | Ministry of New and Renewable Energy               |
| MoEFCC       | Ministry of Environment, Forest and Climate Change |
| MT           | Million tonnes                                     |
| NDC          | Nationally Determined Contribution                 |
| PLI          | Production Linked Incentive                        |
| PSP          | Pumped storage plant                               |
| PV           | Photovoltaic                                       |
| VGF          | Viability gap funding                              |

| Item     | Title                                                    | Page |
|----------|----------------------------------------------------------|------|
| Figure 1 | Simplified duck curve: midday decline and evening ramp   | 8    |
| Figure 2 | Coal value chain in India                                | 9    |
| Figure 3 | Solar PV and battery storage value chains                | 10   |
| Figure 4 | Storage delivered against storage required               | 11   |
| Figure 5 | Districts of India containing a coal-fired power plant   | 13   |
| Figure 6 | Solar and wind resource suitability against coalfields   | 17   |
| Table 1  | Installed capacity by source, June 2026                  | 6    |
| Table 2  | CEA projection of the generation mix to 2035-36          | 7    |
| Table 3  | Storage requirement and commissioning status             | 11   |
| Table 4  | Thermal plant categories under the 2025 SO₂ notification | 13   |
| Table 5  | Summary of challenges, causes and risks                  | 17   |

# 1. Introduction

India is the world's most populous country (UN DESA, 2024) and, after China and the United States, the third-largest national consumer of electricity (IEA, n.d.), and it is attempting something no country of comparable size has managed: to grow its power system rapidly while changing the fuel that system runs on. For seven decades Indian electricity has meant coal. Within the last decade, however, solar photovoltaic generation has moved from the margins to the centre of national planning, and the Central Electricity Authority now projects that solar will be the largest single source of installed capacity by the middle of the next decade.

This shift is usually called an energy transition, but that phrase obscures what is happening. India is not replacing coal; it is adding solar on top of coal while coal output continues to grow. Non-fossil sources crossed half of installed capacity in 2025, five years ahead of the country's Paris pledge, yet coal still produces roughly 70 per cent of the electricity consumers actually receive (CREA, 2026). The gap between capacity share and generation share is the central analytical problem of this paper, and the reason storage has become the decisive technology rather than a supporting one. This paper aims to analyse the resource-related challenges associated with India's transition from coal-dependent electricity generation towards solar power and energy storage, considering resource availability, infrastructure, value chains, environmental impacts and socioeconomic risks. It addresses one research question: how far can solar power and energy storage replace coal in India's power system, and which resource constraints limit this substitution?

Section 2 introduces the country and the relevance of its energy sector. Section 3 sets out the resource: what India has, produces, consumes and trades. Section 4 describes the infrastructure and value chains built around coal, solar and storage. Section 5 discusses the environmental problems connected to resource use, including those created by the clean pathway itself. Section 6 concludes. The analysis draws on official statistics from the CEA, the Ministry of Coal and MNRE, on policy research from NITI Aayog, CEEW, IEEFA and IISD, and on peer-reviewed literature. Figures are current to mid-2026.

The paper applies a qualitative desk-research approach. It draws on official statistics and policy documents from Indian government institutions, reports from international and independent research organisations, and peer-reviewed academic studies. Evidence was compared across sources to distinguish installed capacity from actual electricity generation and to assess the technical, environmental and socioeconomic implications of the transition.

# 2. Country Overview

## 2.1 Geography, Population and Development Status

India occupies the greater part of the South Asian subcontinent, extending from about 8°N to 37°N with a land area of some 3.29 million km², the seventh largest in the world (World Bank, 2026). Most of the country lies within the tropical and subtropical belt, receiving four to seven kilowatt-hours of solar irradiation per square metre per day across roughly 300 clear days a year (MNRE, n.d.). Few large economies have a solar resource this good distributed this evenly. The climate is dominated by the southwest monsoon, which suppresses solar output for a season, drives wind generation that peaks when solar is weakest, and governs water availability for thermal cooling. Seasonal complementarity between wind and solar is therefore a structural feature of the resource base, although Mohan et al. (2022) find that the high seasonality of Indian wind makes it a poor companion for short-duration battery storage compared with the steadier output of solar. Temperature extremes are becoming an energy variable rather than merely a climatic one: heatwaves across the northern plains have repeatedly driven record peak demand, with the evening peak emerging as the most difficult hour of the Indian year to serve.

The population is approximately 1.46 billion and the World Bank classifies India as a lower-middle-income economy (World Bank, 2026). India is one of the world's largest economies and ranks third globally by purchasing power parity; its precise nominal ranking depends on the reporting year and exchange-rate assumptions. Growth has run at roughly 6 to 7 per cent a year. The structure of that economy is uneven: manufacturing has remained rangebound at about 17.5 per cent of gross value added for two decades, while agriculture contributes some 14.7 per cent of GVA yet employs 46.1 per cent of the workforce (NITI Aayog and Crisil Intelligence, 2026). India's Human Development Index value places it in the medium human development group (UNDP, 2025). Per capita electricity consumption was about 1,395 kWh in 2023-24, well under half the world average, which means the demand growth still ahead is larger than the demand currently met. The CEA projects peak demand rising to 459 GW by 2035-36 and total requirement to 3,365 billion units, implying compound annual growth of 5.58 and 6.41 per cent respectively; installed capacity would roughly double to 1,121 GW, requiring about USD 2.2 trillion of investment (CEA, cited in Down To Earth, 2026a).

This context frames India's international position. Indian policy rejects externally imposed phase-out timelines on grounds of common but differentiated responsibilities, a principle established in the UN climate regime (UNFCCC, 1992). National commitments are framed around net zero by 2070, a 45 per cent cut in the emissions intensity of GDP by 2030 against 2005, and a non-fossil capacity share already achieved. India has announced a 2035 target of reducing the emissions intensity of GDP by 47 per cent from its 2005 level and increasing the non-fossil share of installed electricity capacity to 60 per cent (Climate Action Tracker, 2026).

## 2.2 Relevance of the Energy Sector

Energy is where India's development ambitions, environmental problems and climate obligations intersect. The power sector accounts for over half of national carbon dioxide emissions, and roughly 40 per cent of emissions derive from coal-fired generation specifically (Mohan et al., 2022). Coal plants are simultaneously one of the largest industrial sources of air pollution (Singh et al., 2024), a major industrial water user, and the anchor of regional economies across the eastern and central states. At the same time solar capacity has grown from about 4 GW in 2015 to more than 162 GW by mid-2026, with 34.95 GW added in 2025-26 alone. The tension between these two facts is what makes the sector analytically interesting.

# 3. Current Status of the Energy Resource

## 3.1 Resource Endowment

The total geologic coal resource for India is 400,715.45 million tonnes as per Geological Survey of India inventory on 1st April 2025 (as available from the Ministry of Coal, 2026a). Distribution is highly concentrated: Odisha holds 100,975.78 million tonnes, Jharkhand 93,254.06, Chhattisgarh 85,263.22, West Bengal 34,386.09, Madhya Pradesh 33,563.62 and Telangana 23,288.62. All are located in the east and centre, making long-distance transport a major problem, since the biggest demand centres are in the west and south.

The endowment is not evenly distributed. The quantity of coking coal in the resource is about nine per cent only, with prime coking grade of only 5,443 million tonnes. The rest has a low calorific value and a high ash content, leading to an increase in the volume of ash generated per unit of electricity produced, and of ash disposal requirements. Domestic coking coal contains between 18 and 49 per cent ash in its raw state, so it must be washed to below 18 per cent ash and blended with imported coal containing less than 9 per cent; Coal India's ten washeries yielded 1.4 MT of washery coking coal between April and November 2025 against a target of 3.59 MT (Ministry of Coal, 2026f). Barriers to substitution of solar in coal-intensive industry are organisational, financial, and not just technical, as intermittency of supply is one of the most commonly cited barriers, Sangode (2024) concludes.

The solar resource is uniformly distributed and is highest at just the right time where coal is least available—Rajasthan, Gujarat, Madhya Pradesh, Karnataka, Andhra Pradesh and Tamil Nadu. One of the lesser talked about aspects of the Indian transition is this geographic inversion. A redistribution of fiscal revenues, employment and political power can occur between coal and solar wealth states due to its shift between states.

## 3.2 Installed Capacity and Generation

As of 30 June 2026 installed capacity stood at 548,858 MW. Non-fossil sources accounted for 297,369 MW (54.18 per cent) and fossil fuels 251,489 MW (45.82 per cent). Coal was the biggest single source at 224,158 MW and solar at 162,152 MW (CEA, 2026a).

*Table 1: Installed capacity by source, 30 June 2026.*

| Source                                | Capacity (MW) | Share (%) |
|---------------------------------------|---------------|-----------|
| Coal                                  | 224,158       | 40.84     |
| Lignite, gas and diesel               | 27,331        | 4.98      |
| Total fossil fuel                     | 251,489       | 45.82     |
| Solar                                 | 162,152       | 29.54     |
| Wind                                  | 57,443        | 10.47     |
| Hydro (incl. pumped storage)          | 52,065        | 9.49      |
| Biomass, waste-to-energy, small hydro | 16,929        | 3.08      |
| Nuclear                               | 8,780         | 1.60      |
| Total non-fossil fuel                 | 297,369       | 54.18     |
| Total installed capacity              | 548,858       | 100.00    |

*Source: Author’s compilation based on CEA (2026a).*

The capacity table tells only part of the story, and the more important part is missing from it. Coal accounts for 41 per cent of capacity but roughly 70 per cent of electricity generated in 2025-26, because thermal plants run at far higher load factors than variable renewables: a coal unit may achieve 60 to 80 per cent over a year, a solar plant about 19 to 20 per cent (Mohan et al., 2022). Any analysis reporting only the non-fossil capacity share substantially overstates how far the generation mix has moved.

*Table 2: CEA projection of installed capacity and generation mix to 2035-36.*

| Indicator                    | 2025-26           | 2035-36 (projected) |
|------------------------------|-------------------|---------------------|
| Total installed capacity     | ~520 GW           | 1,121 GW            |
| Solar capacity               | 141 GW (Jan 2026) | 509 GW              |
| Coal capacity                | 227.8 GW          | 315 GW              |
| Non-fossil share of capacity | 52%               | 70%                 |
| Coal share of generation     | ~64% (2026-27)    | ~49%                |
| Storage capacity             | negligible        | 174 GW / 888 GWh    |
| Peak demand                  | —                 | 459 GW              |

*Source: Author’s compilation based on CEA projections reported by Down To Earth (2026a).*

The gap is visible in operational planning. The CEA's generation programme for 2025-26 targets 1,725 billion units from thermal, hydro and nuclear stations of 25 MW and above, excluding solar and wind entirely because they are not centrally scheduled (CEA, 2026b). Its longer-term projections acknowledge the same point: coal and lignite generation falls from around 64 per cent of output in 2026-27 to about 49 per cent by 2035-36, while coal capacity still grows from 227.8 GW to 315 GW (CEA, 2026, cited in Down To Earth, 2026a). Coal's recent generation share and the CEA's projected future share refer to different base years — 2025-26 actual against 2026-27 and 2035-36 projections — and should not be read as conflicting measurements. This is a phase-down of relative importance, not a phase-out.

## 3.3 Production, Consumption and Trade

Domestic raw coal production reached 1,047.52 MT in 2024-25 against a target of 1,080.20 MT, a 4.98 per cent increase. Coal India produced 781.06 MT against a target of 838.20 MT, while captive and commercial miners produced 197.46 MT, exceeding their target by 16 per cent. The 2025-26 target was raised to 1,150.63 MT (Ministry of Coal, 2026a). Two features deserve attention: the public sector consistently underperforms its targets while commercial miners exceed theirs, and coal demand is projected to rise from 1,443.65 MT in 2025-26 to 1,665.05 MT by 2029-30. The Ministry of Coal is planning for a fifteen per cent demand increase across the same years in which solar capacity is expected to triple.

Imports met about 19 per cent of coal demand in 2024-25 (243.62 MT against demand of 1,267.13 MT), a share the Ministry of Coal describes more broadly as 20 to 25 per cent. Total imports fell 7.90 per cent in 2024-25 to 243.62 MT (Ministry of Coal, 2026b). The composition of that decline is more revealing than the total: between April and October 2025 coking coal imports rose 13.99 per cent while imports for imported-coal power plants fell 18.36 per cent and blending imports fell 58.68 per cent. Import substitution succeeds in power, where domestic coal can substitute, and fails in steel, where it cannot.

A second dependency has grown alongside. India imported modules and cells worth Rs 32,200 crore in the first eleven months of FY2025, down from Rs 51,500 crore in FY2024, a decline attributed largely to domestic content rules rather than reduced dependence (NITI Aayog and Crisil Intelligence, 2026). Dependence remains close to 100 per cent for polysilicon, above 90 per cent for wafers, above 60 per cent for cells and above 40 per cent for modules. China supplied around 59 per cent of photovoltaic imports in 2024. India is trading a coal import bill for a component and critical-mineral import bill — a change in the nature of the exposure rather than its elimination, and a change in kind, since coal can be stockpiled and substituted domestically whereas wafer capacity takes years to build.

## 3.4 Major Challenges and Trends

Four challenges define the situation. First, the shape of the daily load curve. Solar peaks around midday while Indian demand peaks after sunset, when cooling and lighting coincide. As solar penetration rises, the residual load that thermal plants must serve develops a steep evening ramp — the so-called duck curve. This is the single most important operational constraint on further solar deployment and the reason storage has moved to the centre of planning.

![](image1.png)

*Figure 1. Simplified duck curve showing the midday decline and evening ramp in net electricity demand. Source: Author’s illustration based on the load-profile discussion in CEA (2026b).*

Second, transmission and grid integration. Renewable growth has outpaced the network, producing curtailment and underutilised capacity in renewable-rich states, and substantial contracted capacity has faced delays securing power purchase agreements (IEEFA, 2025). The government characterises the recent moderation in additions not as stagnation but as a deliberate shift from expansion to system integration (IISD, 2026).

Third, distribution company finances. State DISCOMs are the ultimate buyers, and their willingness to sign long-term contracts — particularly for storage, whose cost does not yet correspond to a mature revenue stack — determines what gets built (Norton Rose Fulbright, 2026).

Fourth, cost. Mohan et al. (2022) modelled hybrid solar–wind–battery systems replicating a coal plant's generation profile in Karnataka, Gujarat and Tamil Nadu, and found levelised costs of Rs 10–14 per kWh against a marginal cost of roughly Rs 3.0 per kWh for existing coal. Displacing coal without carbon pricing would require solar capital costs falling to at least USD 250/kW and storage costs at least 50 per cent below then-current levels. They also found that relaxing availability from 100 to 99 per cent of hours cut levelised costs by about 40 per cent — evidence that a small number of difficult hours drives most of the cost, and that cheap flexibility for those hours matters more than very large quantities of storage.

# 4. Infrastructure and Value Chains

## 4.1 The Coal Value Chain

![](image2.png)

*Figure 2. The coal value chain in India, from mining to electricity supply, with its two main side streams. Source: Author’s illustration based on Ministry of Coal (2026c) and IEEFA (2023).*

The chain begins in the opencast and underground mines of the eastern states, overwhelmingly operated by Coal India and its subsidiaries. Coal moves principally by rail, and freight revenue from coal cross-subsidises passenger services on Indian Railways (IEEFA, 2023), which makes the railway an interested party in the pace of any transition. From the railhead it reaches pithead and load-centre stations operated by NTPC, state generators and independent producers. Downstream sit two further chains: ash, and the regulated tariff chain through which generators sell to DISCOMs at politically determined rates.

The scale of this chain is best measured in people. Coal India alone employed 214,333 people as of January 2026 and operates 310 working mines across eight states; Singareni Collieries employs a further 40,186 (Ministry of Coal, 2026c). The Coal Mines Provident Fund Organisation was servicing 327,262 subscribers and 477,477 pensioners at the end of 2025. Commercial mining has added a second layer: 136 blocks auctioned to date carry a cumulative peak rated capacity of 325.04 MTPA, expected capital investment of Rs 48,756.60 crore and estimated direct and indirect employment of 439,447, concentrated in Odisha and Jharkhand (Ministry of Coal, 2026d). These commitments were made in the same years the country committed to net zero.

The coal sector is also diversifying its own activities. The Ministry of Coal targets 22.5 GW of renewable capacity across its undertakings by 2029-30, of which 2,076 MW was commissioned by December 2025; five pumped storage projects are planned; and NLCIL has agreed with the Bhabha Atomic Research Centre to pilot extraction of rare earth elements from fly ash (Ministry of Coal, 2026e). A coal utility mining its own combustion waste for wind-turbine and vehicle magnet inputs illustrates precisely how entangled the two pathways have become.

The changeover also relies on the transmission grid connecting western and southern states where resources are located with the big markets. The Green Energy Corridor programme, inter-state transmission charge cancellation and high voltage line projects are aimed at moving renewable generation but are held up, causing congestion and curtailment. Thus, adding solar capacity, without coordinating that transmission and storage, results in a larger capacity without an equivalent increase in usable electricity (CEA, 2026b).

## 4.2 Solar Generation Infrastructure

The solar value chain runs from raw materials through polysilicon, ingots, wafers, cells and modules to project development, electricity generation, delivery to the grid or the consumer, and finally collection and recycling. India's position is strong at the downstream end and weak upstream, a point developed in Section 4.4. Solar infrastructure itself has developed along two tracks. The first is utility-scale: large parks on aggregated land with pre-arranged evacuation, tendered competitively. This model delivered the cost reductions of the last decade by removing land and grid-connection risk from the developer.

![](image3.png)

*Figure 3. Solar PV and battery storage value chains, showing where India is established, developing or import-dependent. Source: Author’s illustration based on NITI Aayog and Crisil Intelligence (2026).*

The second track is distributed rooftop generation, which underperformed for a decade and has recently accelerated beyond recognition. Under PM Surya Ghar: Muft Bijli Yojana, launched in February 2024 with an outlay of Rs 75,021 crore, more than 50.06 lakh rooftop installations had been completed by August 2026, totalling 14.8 GW, with Rs 28,024 crore released as direct benefit transfer and nearly 19 lakh households reporting zero bills (MNRE, 2026). The preceding ten years produced 7.94 lakh installations in total. The daily rate rose 3.2 times in nine months, from 5,038 in October 2025 to about 16,328 in July 2026.

Rooftop solar changes the physics of the distribution network as well as its economics. Generation behind the meter reduces daytime demand on the DISCOM, which is precisely the demand it earns most reliably from, while leaving the evening peak untouched — which is why Rs 3,807.6 crore in DISCOM incentives is structural rather than incidental, compensating utilities for revenue the scheme removes. More than 12 lakh households earned Rs 421 crore from surplus exports in FY2024-25, about Rs 3,500 each.

## 4.3 Storage Infrastructure

Storage is the newest element of the system and the one on which the credibility of the transition rests. The CEA estimates 411.4 GWh will be required by 2031-32, rising to 888 GWh by 2035-36 (IEEFA, 2025; Down To Earth, 2026a).

*Table 3: Storage requirement, tendering and commissioning status.*

| Indicator                         | Status                                |
|-----------------------------------|---------------------------------------|
| Requirement by 2031-32 (CEA)      | 411.4 GWh (236.2 BESS + 175.2 PSP)    |
| Cumulative pipeline, end-2025     | 224 GWh (from 122 GWh a year earlier) |
| Tendered during 2025              | 102 GWh across 69 tenders             |
| Cumulative commissioned, end-2025 | 758.4 MWh                             |
| Expected commissioning in 2026    | ~5 GWh                                |
| VGF Tranche-II (2025)             | Rs 5,400 crore for 30 GWh             |

*Source: Author’s compilation based on IEEFA (2025), Sen (2026) and CEA projections.*

![](image4.png)

*Figure 4. Storage delivered against storage required, logarithmic scale. Source: Author’s illustration based on IEEFA (2025), Sen (2026) and CEA projections.*

The battery value chain runs from critical-mineral extraction through refining to cell manufacture, then packs and battery-management systems, storage projects, grid services and finally reuse and recycling. India currently participates mainly in the last four stages. Lithium-ion cells are overwhelmingly imported, and the upstream refining of lithium, cobalt, nickel and graphite is concentrated in China, so the storage build-out reproduces the same upstream dependence already described for solar modules.

The contrast between tendering and commissioning is the revealing feature. Roughly 102 GWh was tendered in a single year while cumulative commissioned storage stood at 758.4 MWh — a ratio of well over a hundred to one. The build cycle is 18 to 24 months and will see around 5 GWh going on line in 2026 (Sen, 2026), a procurement success rather than an operational one.

Viability gap funding has been decisive. It is not strictly a subsidy but a capital grant that closes the gap between what a storage project costs and what it can earn at a tariff a DISCOM is willing to sign, and it exists because the revenue streams that make storage pay elsewhere have not yet developed in India. Under the second tranche, with lower support per unit, successive auctions cleared at Rs 1.77, Rs 1.65 and finally Rs 1.48 lakh/MW/month, while a comparable project without support cleared at Rs 2.80 lakh/MW/month (Sen, 2026). Falling tariffs alongside reduced support suggest that bidders were pricing in continued declines in cell costs. Those expectations are not guaranteed: battery price declines are slowing, and Chinese measures to consolidate production and restrict exports could reverse them. If the assumptions behind these tariffs prove wrong, projects may be awarded but never financed.

Regulatory support has developed alongside procurement. Inter-state transmission charges have been waived for pumped storage and solar-plus-storage projects until 2028, storage has been defined as a distinct asset class, and the CEA has advised that future solar tenders include at least two hours of storage equal to 10 per cent of solar capacity. This is an advisory rather than a mandate, which is an important distinction. Barbar, Mallapragada and Stoner (2023) show that where demand grows as quickly as India's, storage is needed not only to shift existing demand but also to make new variable capacity usable.

## 4.4 Manufacturing and Stakeholders

The polysilicon stage through the ingot, wafer, cell and module stages make up the solar manufacturing chain. India has developed very strong capacity at the last, but not at the first three. In 2014, India had an ALMM capacity of around 2.3 GW, which has since increased to 100 GW by August 2025 and 183 GW by May 2026, making it the second largest module manufacturer, while the cell capacity has risen to 25 GW and the wafer capacity to nearly 2 GW (NITI Aayog and Crisil Intelligence, 2026). The asymmetry is structural, meaning that the manufacture of cells costs around Rs 400-500 crore per GW compared to Rs 80-90 crore for the assembly of modules, and it is more technologically challenging. In 2024, China accounted for 93-98 per cent of the polysilicon production and 95 per cent of the wafer capacity.

This growth was supported by two schemes: One, the Rs 24,000 crore PLI scheme to incentivize some 48 GW of integrated capacity and another, the extension of ALMM to domestic cells from June 2026 and ingots and wafers from June 2028. IEEFA (2026) notes that module capacity is currently almost 7 times cell capacity, with levels of utilisation at 35–40 per cent compared to sustainable levels of 50–65 per cent. The concentration issue is equally evident in export figures: India's PV exports rose by approximately eight times from FY2018 to FY2025, reaching to USD 1.2 billion, with 97 per cent of the total being the United States and a policy shift in the latter could cut the majority of India's markets virtually overnight. The stakeholders across these chains are the three energy ministries, the CEA and the tariff commissions, the public undertakings, the financially constrained state DISCOMs, private developers and manufacturers, and — at the receiving end — coal-district workers, farmers whose land is acquired, and households now generating on their own roofs.

# 5. Environmental Problems and Resource Connections

## 5.1 Air Pollution and the Sulphur Dioxide Rollback

Coal combustion is a principal source of particulate matter, sulphur dioxide, oxides of nitrogen and mercury in a country whose ambient air quality already ranks among the worst in the world. In December 2015 MoEFCC notified emission standards requiring compliance within two years. The deadline was then extended three times — in March 2021, September 2022 and December 2024 — so that ten years after the standard almost nothing had been required of anyone. On 11 July 2025 the ministry issued a notification that did not extend the deadline again but narrowed its scope, replacing a uniform mandate with a category-based regime (CMS IndusLaw, 2025).

*Table 4: Categorisation of thermal power plants under the July 2025 notification.*

| Category | Definition                                       | Requirement                           |
|----------|--------------------------------------------------|---------------------------------------|
| A        | Within 10 km of NCR or cities above one million  | Comply by December 2027               |
| B        | Near critically polluted or non-attainment areas | Case-by-case; December 2028 otherwise |
| C        | All other locations                              | Exempt, subject to stack height norms |

*Source: Author’s compilation based on the MoEFCC notification of 11 July 2025 and CMS IndusLaw (2025).*

Because most Indian capacity falls into Category C, the effect was to exempt roughly 78 to 80 per cent of coal-fired capacity (Mongabay India, 2025). Rating agency analysis welcomed the change, estimating avoided capital expenditure of Rs 87,000–1,16,000 crore and annual tariff savings of Rs 19,000–24,000 crore (CareEdge, 2025, cited in Tribune India, 2025).

![](image5.png)

*Figure 5. Districts of India containing a coal-fired power plant, by installed capacity. Source: Barbhaya et al. (2022), Figure 1, reproduced under a Creative Commons Attribution 4.0 International licence.*

The peer-reviewed evidence on the health burden is substantial. Barbhaya et al. (2022) compared the 60 districts containing a plant above 1,000 MW with districts containing none, attributing approximately 47,000 premature adult deaths in 2014 to large coal plants alone. Singh et al. (2024) sharpen the policy implication considerably: units producing just 3.5 per cent of coal-fired generation, and under 3 per cent of capacity, account for 25 per cent of annual premature mortality from the sector.

If a quarter of the damage comes from three per cent of the fleet, a blanket exemption based on geography is close to the least efficient instrument available; a targeted requirement on the worst-performing units would have captured most of the health benefit at a fraction of the cost. The episode illustrates a general point: abating coal pollution and replacing coal generation compete for the same money, and a regulator that relaxes the first is implicitly extending the economic life of the asset the second is meant to displace.

## 5.2 Land, Water, Ash and Mining Impacts

Opencast mining removes vegetation and topsoil, alters hydrology, generates dust and produces acid and saline drainage. Land acquisition displaces communities, frequently including Scheduled Tribe populations in the central forest belt (Kindo, Khan and Kujur, 2026). Jharia is the starkest case: a survey identified 34 active fire sites in 2017, and by 2024-25 the surface fire area had been reduced to 1.53 km². A revised master plan approved in June 2025 with an outlay of Rs 5,940.47 crore identified 15,080 families for relocation, of which about 1,345 had moved by the end of 2025 (Ministry of Coal, 2026f). A programme first approved in 2009 has moved under ten per cent of the families it identified.

These burdens are not evenly distributed. Mining displacement, air pollution and occupational risk are concentrated in coal-producing districts, including areas with significant Scheduled Tribe populations, so the national benefits of coal-fired electricity and its local environmental costs accrue to different people (Ministry of Coal, 2026f; Kindo, Khan and Kujur, 2026). Ethnographic research in Jharkhand's coal belt shows that inadequate compensation and restricted access to land and resources leave many Adivasi households unable either to relocate successfully or to secure livelihoods where they are (Kindo, Khan and Kujur, 2026). Water is the second axis. The large withdrawals for thermal generation are already competing with irrigation and municipal needs, and for several years have necessitated temporary shutdowns during dry years in a country that has approximately 18 per cent of the world's population and 4 per cent of the world's freshwater resources (World Bank, 2026). Ash is the third. The thermal coal burned in Indian power stations is high in ash by international standards, so combustion produces very large volumes of it. Where utilisation in cement or bricks falls short, ash is impounded in ponds; these ponds can collapse, or leachate containing heavy metals can pollute water. The Ministry of Coal has allotted 36 abandoned or non-working mines to 36 thermal power plants for fly-ash disposal (Ministry of Coal, 2026f), addressing a storage problem by transferring ash into the voids left by coal extraction. The volumes of ash pose an ongoing conflict in the area of the thermal stations and depend on the quality of the resource, as described in Section 3.1: The lower the calorific value of the resource and the higher the ash content, the greater the quantity of ash that needs to be mined, burned and stored for every unit of electricity produced.

Coal-fired electricity is also a major contributor to India's greenhouse gas emissions, and climate change feeds back into the power system through more frequent heatwaves, higher cooling demand, reduced thermal plant efficiency and greater pressure on cooling-water availability. The resource challenge is therefore circular: fossil-fuel generation contributes to climatic changes that make reliable electricity supply harder to deliver.

## 5.3 Burdens of the Solar–Storage Pathway

The replacement pathway also carries environmental costs of its own, which differ in kind from those of coal and are smaller in aggregate, but are not absent. Land is the most immediate: utility-scale solar has a large footprint, and in a densely populated country this creates competition with agriculture and common land. Mohan et al. (2022) explicitly identify land-use conflict as a limitation of their own cost analysis.

Batteries carry their own burdens. Lithium, nickel, cobalt and graphite extraction is water-intensive and land-disturbing, and is concentrated in a small number of countries with variable environmental and labour governance. Large battery installations introduce fire and thermal-runaway risks that require engineered separation and monitoring, and cells degrade over roughly ten to fifteen years, so a storage fleet sized in hundreds of gigawatt-hours implies a replacement and disposal stream of the same magnitude. Extended producer responsibility under the Battery Waste Management Rules, together with second-life use of degraded cells in less demanding stationary applications, offers a route to managing this, but the recycling capacity to support it does not yet exist at scale.

End-of-life waste from modules arrives on a similarly predictable schedule. CEEW estimates cumulative photovoltaic waste of approximately 600 kilotonnes by 2030 and around 19,000 kilotonnes by 2050 (CEEW, 2024). A later assessment projects roughly 11,221 kilotonnes by 2047 and calculates that India would need around 299 recycling facilities at a capital investment of Rs 4,274 crore (Tyagi, Badal and Kale, 2025). Solar cells and modules fall within the E-Waste Rules 2022 under extended producer responsibility, but recycling capacity remains nascent. There is a resource-security argument embedded here: discarded modules contain silicon, silver, copper, cadmium and tellurium, several of which India classifies as critical minerals and almost all of which it imports. Recycling could meet an estimated 38 per cent of material demand between 2026 and 2047. Waste management and import substitution are the same problem viewed from two directions.

## 5.4 Future Developments and Risks

Three linkages connect environmental outcomes to resource decisions. First, compliance costs and replacement costs draw on the same constrained resource: relaxing FGD requirements lowered the cost of continuing to operate coal plants exactly when raising it would have improved the relative economics of solar and storage. Second, the young age of the coal fleet converts any accelerated phase-out into a stranded-asset problem; Mohan et al. (2022) calculate a capacity-weighted average age of just thirteen years across three major states and find a 2040 phase-out would strand more than 75 per cent of capacity there. The assets are held to a large extent by public undertakings and financed by public banks; this changes the nature of the environmental decision to a question of public finance. Third, the size of deployment needed to displace coal is large enough to create material land and waste consequences.

The main risks are: Further delay in transmission capacity is likely to result in curtailment; DISCOM weakness will reduce the scope for long-term power-purchase agreements for storage; reliance on Chinese upstream sources will offset fuel security benefits with exposure to components; and module overcapacity will lead to a costly transition and scarcity of cells. Rudnick et al. (2022) conclude that the composition of the mix that emerges is a function of the choices made by regulators among cost, emissions and reliability and that no single path can be said to be dominant in all three areas — the shape of the transition remains very real.

Social risk is the most significant risk, not technical. More than 150 districts rely on fossil fuel supply chains, and commentary on India's coal regions repeatedly argues that the question is not whether India can afford the transition, but who within India will pay for it (Down To Earth, 2026b). The assumption that coal workers can simply move into renewable jobs deserves more scrutiny than it receives. Pai et al. (2020) examined whether the solar and wind resource in coal mining areas is good enough to host the capacity needed to absorb the local workforce. Their conclusion for India is stark: transitioning roughly half a million direct miners into solar jobs would require on the order of 1,000 GW — about six times India's entire installed solar base in 2026 — and there is a near-total geographic mismatch between wind-suitable areas and coal mining areas, so wind is effectively not an option in the Indian coalfields at all.

![](image6.png)

*Figure 6. Solar and wind resource suitability across India overlaid with major coalfields. Source: Pai et al. (2020), Figure 2, reproduced under a Creative Commons Attribution 4.0 International licence.*

This connects directly to the geographic inversion noted in Section 3.1. The districts that lose coal employment are not, for the most part, the districts that gain solar employment, and the answer to displaced miners cannot be that they will find work in the new sector where they already live.

*Table 5: Summary of the main resource-related challenges, their causes and associated risks.*

| Challenge                    | Main cause                                                        | Risk if unaddressed                                          |
|------------------------------|-------------------------------------------------------------------|--------------------------------------------------------------|
| Coal dominance of generation | High load factors of coal plants; evening demand peak             | Emissions and air pollution stay high despite capacity gains |
| Evening ramp (duck curve)    | Solar output peaks at midday while demand peaks after sunset      | Solar curtailment and continued reliance on coal at night    |
| Storage delivery gap         | Tendering far exceeds commissioning; long build cycles            | Capacity added without usable firm supply                    |
| Transmission constraints     | Grid expansion lags renewable additions                           | Congestion, curtailment and stranded output                  |
| DISCOM finances              | Weak utility balance sheets                                       | Reluctance to sign long-term storage contracts               |
| Upstream import dependence   | Polysilicon, wafer, cell and battery supply concentrated in China | Supply-chain disruption and price shocks                     |
| Air pollution and health     | Relaxed SO₂ standards; ageing inefficient units                   | Continued premature mortality in coal districts              |
| Land, water and ash          | Opencast mining, cooling withdrawals, high-ash coal               | Displacement, water competition, ash-pond failures           |
| Just transition              | Coal jobs concentrated where solar potential is weak              | Regional unemployment and inequality                         |

*Source: Author’s synthesis of Sections 3 to 5.*

# 6. Conclusion

India's power sector presents a case in which rapid success on one indicator conceals slow progress on another. Non-fossil sources crossed half of installed capacity in 2025, five years early, and solar reached 162 GW by mid-2026 after the largest single-year addition in the country's history. Yet coal still supplied roughly 70 per cent of electricity in 2025-26, the 2025-26 production target has been raised to 1,150.63 MT, and the CEA's own planning shows coal capacity growing to 315 GW by 2035-36. The reconciliation lies in demand growth and in the daily load curve. India is not choosing between coal and solar; it is adding both, because projected demand requires roughly a doubling of capacity within a decade and because solar alone cannot serve an evening peak. Storage is the mechanism by which that addition could eventually become a substitution, which is why the gap between 102 GWh tendered in a single year and under 1 GWh commissioned is the most important number in this paper.

The environmental analysis points the same way. The dominant burdens — air pollution, ash, mine-affected land, water competition — remain overwhelmingly attributable to coal, and the July 2025 sulphur dioxide notification reduced regulatory pressure on precisely those burdens while improving the economics of continued operation. The solar and storage pathway carries real but smaller burdens in land, module waste and critical minerals, and these are tractable with instruments that already exist in draft.

India should prioritise coordinated investment in transmission, battery and pumped-storage capacity rather than measuring transition progress primarily through installed renewable capacity. Coal-pollution controls should target the highest-damage plants identified in Section 5.1, while retirement planning should protect workers and coal-dependent districts. Domestic solar and battery manufacturing should expand beyond final assembly into upstream materials, cells and recycling. Land-use safeguards, community consultation and circular-economy requirements will be necessary to prevent the low-carbon transition from creating new environmental and social burdens. India's main transition constraints are therefore no longer the physical availability of solar energy alone; they increasingly concern grid flexibility, finance, transmission, manufacturing dependence, environmental governance and regional inequality. A transition that resolves the technical problems while failing the coal districts would not be a successful transition.

# References

# 

Barbar, M., Mallapragada, D.S. and Stoner, R.J. (2023) ‘Impact of demand growth on decarbonizing India’s electricity sector and the role for energy storage’, *Energy and Climate Change*, 4, 100098. https://doi.org/10.1016/j.egycc.2023.100098

Barbhaya, D., Hejjaji, V., Vijayaprakash, A., Rahimian, A., Yamparala, A., Yakkali, S., Muralidharan, A. and Khetan, A.K. (2022) ‘The burden of premature mortality from coal-fired power plants in India is high and inequitable’, *Environmental Research Letters*, 17(10), 104022. https://doi.org/10.1088/1748-9326/ac91e3

Central Electricity Authority (CEA) (2026a) *All India installed capacity (in MW) of power stations as on 30.06.2026*. New Delhi: Central Electricity Authority. Available at: https://cea.nic.in/installed-capacity-report/ (Accessed: 20 September 2026).

Central Electricity Authority (CEA) (2026b) *Load generation balance report 2025-26*. New Delhi: Central Electricity Authority. Available at: https://cea.nic.in/wp-content/uploads/l_g_b_r_reports/2024/LGBR_2025_26.pdf (Accessed: 20 September 2026).

Centre for Research on Energy and Clean Air (CREA) (2026) *India power sector review 2025: record clean energy deployment drives historic decline in coal generation*. Helsinki: CREA. Available at: https://energyandcleanair.org/publication/india-power-sector-review-2025/ (Accessed: 21 September 2026).

Climate Action Tracker (2026) *India: country assessment*. Available at: https://climateactiontracker.org/countries/india/ (Accessed: 20 September 2026).

CMS IndusLaw (2025) ‘The Environment Ministry exempts certain thermal power plants from installation of flue gas de-sulfurization system’, 25 July. Available at: https://www.mondaq.com/pdf/1655860.pdf (Accessed: 20 September 2026).

Council on Energy, Environment and Water (CEEW) (2024) *Robust recycling of increasing solar waste critical for India’s energy security*. New Delhi: Council on Energy, Environment and Water. Available at: https://www.ceew.in/press-releases/robust-recycling-increasing-solar-waste-critical-indias-energy-security-ceew (Accessed: 20 September 2026).

Down To Earth (2026a) ‘India’s power capacity to double to 1,121 GW by 2035-36 as solar leads energy transition’, *Down To Earth*, 20 March. Available at: https://www.downtoearth.org.in/energy/indias-power-capacity-to-double-to-1121-gw-by-2035-36-as-solar-leads-energy-transition-ceas-20th-electric-power-survey-midterm-review (Accessed: 20 September 2026).

Down To Earth (2026b) ‘India’s energy transition: can coal-dependent regions share a just and inclusive green future?’, *Down To Earth*. Available at: https://www.downtoearth.org.in/climate-change/indias-energy-transition-who-pays-the-price (Accessed: 20 September 2026).

IISD (2026) *Mapping India’s energy transition*. International Institute for Sustainable Development. Available at: https://www.iisd.org/publications/digital-story/mapping-india-energy-transition (Accessed: 20 September 2026).

Institute for Energy Economics and Financial Analysis (IEEFA) (2023) *Coal: a heavy burden on the Indian Railways*. Available at: https://ieefa.org/sites/default/files/2023-12/Coal%20a%20heavy%20burden%20on%20Indian%20Railways_Dec23.pdf (Accessed: 21 September 2026).

Institute for Energy Economics and Financial Analysis (IEEFA) (2025) *India’s battery storage boom: getting the execution right*. Institute for Energy Economics and Financial Analysis. Available at: https://ieefa.org/resources/indias-battery-storage-boom-getting-execution-right (Accessed: 20 September 2026).

Institute for Energy Economics and Financial Analysis (IEEFA) (2026) *Assessing overcapacity risk in India’s solar PV manufacturing market*. Institute for Energy Economics and Financial Analysis. Available at: https://ieefa.org/resources/assessing-overcapacity-risk-indias-solar-pv-manufacturing-market (Accessed: 20 September 2026).

International Energy Agency (IEA) (n.d.) *India: country profile*. Paris: IEA. Available at: https://www.iea.org/countries/india (Accessed: 21 September 2026).

Kindo, N., Khan, A.T.A. and Kujur, A. (2026) ‘Staying in place: immobility of Adivasi communities in the coal mining regions of Jharkhand, India’, *Regional Environmental Change*, 26, 31. https://doi.org/10.1007/s10113-025-02515-5

Ministry of Coal (2026a) *Annual report 2025-26, Chapter 2: The year at a glance*. Government of India. Available at: https://coal.nic.in/en/public-information/reports/annual-report (Accessed: 20 September 2026).

Ministry of Coal (2026b) *Annual report 2025-26, Chapter 9: Coal and lignite production*. Government of India. Available at: https://coal.nic.in/en/public-information/reports/annual-report (Accessed: 20 September 2026).

Ministry of Coal (2026c) *Annual report 2025-26, Chapter 1: Organisational structure and functions*. Government of India. Available at: https://coal.nic.in/en/public-information/reports/annual-report (Accessed: 20 September 2026).

Ministry of Coal (2026d) *Annual report 2025-26, Chapter 6: Auction of coal blocks for commercial mining*. Government of India. Available at: https://coal.nic.in/en/public-information/reports/annual-report (Accessed: 20 September 2026).

Ministry of Coal (2026e) *Annual report 2025-26, Chapter 4: Diversification agenda of CPSUs*. Government of India. Available at: https://coal.nic.in/en/public-information/reports/annual-report (Accessed: 20 September 2026).

Ministry of Coal (2026f) *Annual report 2025-26, Chapter 3: Policy initiatives and reform measures*. Government of India. Available at: https://coal.nic.in/en/public-information/reports/annual-report (Accessed: 20 September 2026).

Ministry of New and Renewable Energy (MNRE) (2026) ‘PM Surya Ghar: Muft Bijli Yojana achieves milestone of over 50 lakh rooftop solar installations’. Press Information Bureau release ID 2294208, Ministry of New and Renewable Energy, 4 August. Available at: https://www.pib.gov.in/PressReleasePage.aspx?PRID=2294208 (Accessed: 20 September 2026).

MNRE (n.d.) *Solar overview*. Ministry of New and Renewable Energy, Government of India. Available at: https://mnre.gov.in/en/solar-overview/ (Accessed: 20 September 2026).

Mohan, A. et al. (2022) ‘Sustained cost declines in solar PV and battery storage needed to eliminate coal generation in India’, *Environmental Research Letters*, 17(11), 114043. https://doi.org/10.1088/1748-9326/ac98d8

Mongabay India (2025) ‘Sulphur dioxide emission norms relaxed for thermal power plants’, *Mongabay India*, 15 July. Available at: https://india.mongabay.com/short-article/2025/07/sulphur-dioxide-emission-norms-relaxed-for-thermal-power-plants/ (Accessed: 21 September 2026).

NITI Aayog and Crisil Intelligence (2026) *Key sectors to position India as a global manufacturing hub, Volume I*. New Delhi: NITI Aayog. Available at: https://www.niti.gov.in/sites/default/files/2026-08/Key-Sectors-to-Position-India-as-a-Global-Manufacturing-Hub.pdf (Accessed: 20 September 2026).

Norton Rose Fulbright (2026) *Key takeaways for India from the International Energy Agency’s Electricity 2026 report*. Available at: https://www.nortonrosefulbright.com/en/knowledge/publications/5e35b73b/key-takeaways-for-india-from-the-international-energy-agency-s-electricity-2026-report (Accessed: 20 September 2026).

Pai, S., Zerriffi, H., Jewell, J. and Pathak, J. (2020) ‘Solar has greater techno-economic resource suitability than wind for replacing coal mining jobs’, *Environmental Research Letters*, 15(3), 034065. https://doi.org/10.1088/1748-9326/ab6c6d

Rudnick, I. et al. (2022) ‘Decarbonization of the Indian electricity sector: technology choices and policy trade-offs’, *iScience*, 25(4), 104017. https://doi.org/10.1016/j.isci.2022.104017

Sangode, P.B. (2024) ‘Systematic modelling of barriers to solar energy integration in coal-intensive steel manufacturing settings: a case study in India’, *Clean Energy*, 8(6), pp. 283–295. https://doi.org/10.1093/ce/zkae102

Sen, D. (2026) ‘India’s energy storage market in 2025: from tenders to scaled deployment’, *Energy-Storage.news*, 20 January. India Energy Storage Alliance. Available at: https://www.energy-storage.news/indias-energy-storage-market-in-2025-from-tenders-to-scaled-deployment/ (Accessed: 20 September 2026).

Singh, K., Peshin, T., Sengupta, S., Thakrar, S.K., Tessum, C.W., Hill, J.D., Azevedo, I.M.L. and Luby, S.P. (2024) ‘Air pollution mortality from India’s coal power plants: unit-level estimates for targeted policy’, *Environmental Research Letters*, 19(6), 064016. https://doi.org/10.1088/1748-9326/ad472a

Tribune India (2025) ‘Exemption of FGD mandate is a positive for coal-based power plants: CareEdge’, *The Tribune*, 20 July. Available at: https://www.tribuneindia.com/news/business/exemption-of-fgd-mandate-is-a-positive-for-coal-based-power-plants-careedge (Accessed: 20 September 2026).

Tyagi, A., Badal, P. and Kale, A. (2025) *How big is the solar module recycling industry in India?* New Delhi: Council on Energy, Environment and Water. Available at: https://www.ceew.in/publications/solar-module-waste-and-recycling-roadmap-by-2047 (Accessed: 20 September 2026).

UN DESA (2024) *World population prospects 2024*. New York: United Nations, Department of Economic and Social Affairs, Population Division. Available at: https://population.un.org/wpp/ (Accessed: 21 September 2026).

UNDP (2025) *Human Development Report 2025: country insights — India*. New York: United Nations Development Programme. Available at: https://hdr.undp.org/data-center/specific-country-data#/countries/IND (Accessed: 20 September 2026).

UNFCCC (1992) *United Nations Framework Convention on Climate Change*. New York: United Nations. Available at: https://unfccc.int/resource/docs/convkp/conveng.pdf (Accessed: 21 September 2026).

World Bank (2026) *World Development Indicators: India*. Washington, DC: World Bank. Available at: https://data.worldbank.org/country/india (Accessed: 20 September 2026).
