# Manual review of the baseline answers

Model: `qwen2.5:3b`, hybrid retrieval, k=5, December 2026. These are the 24 answerable questions.

Each answer was compared with the text of the plan and marked right, partly right or wrong.

Page numbers are PDF page numbers, as shown in DocChat, not the numbers printed on the page.

Totals: 16 right, 5 partly right, 3 wrong.

## 1. What is Tallinn's greenhouse gas reduction target for 2030?

**Document:** talinn_climate_plan.pdf, expected on page 4, 8, 11, 15, 17, 23

**Expected:** A 40% reduction by 2030 compared with the base year 2007.

**DocChat answered:**

> I couldn't find that in your documents.

**Cited:** nothing

**The PDF says (p. 4):** "...action plan to fulfil the commitment set out in the Covenant of Mayors to reduce greenhouse gas emissions of cities by 40% by the year 2030. Climate-neutral Tallinn is based on the European Commission’s Green Deal and the European Union’s long-term vision ‘A..."

**Mark:** Wrong. Said "not found", but the plan states the 40% target.

## 2. By what year does Tallinn aim to be climate neutral?

**Document:** talinn_climate_plan.pdf, expected on page 4, 8, 10

**Expected:** 2050.

**DocChat answered:**

> Tallinn aims to be climate neutral by the year 2050 [1][3].

**Cited:** pp. 7-9, pp. 9-11

**The PDF says (p. 4):** "...document that specifies the strategic goal of the development strategy Tallinn 2035 to achieve climate neutrality by 2050 and creates a specific action plan to fulfil the commitment set out in the Covenant of Mayors to reduce greenhouse gas emissions of cities..."

**Mark:** Right

## 3. What does Tallinn plan to do about public transport?

**Document:** talinn_climate_plan.pdf, expected on page 23, 25, 26, 27

**Expected:** Make it free of fossil fuels by 2035, develop a new route network, create convenient transfer nodes, and improve stops and vehicles.

**DocChat answered:**

> Tallinn plans to shift to a complete use of non-fossil fuels in public transport. A complete shift to the use of non-fossil fuels in public transport is one of the measures proposed in the action plan Climate-neutral Tallinn. [3]

**Cited:** pp. 4-5

**The PDF says (p. 27):** "...stress), solve freight and service logistics problems and reduce dependence on international transport fuel supplies. By 2035, public transport will be free of fossil fuels. Actions: ⚫creation of cycling and light mobility systems in cooperation with the private sector ⚫integration..."

**Mark:** Partly right. True, but misses the 2035 deadline, route network, transfer nodes and better stops.

## 4. When will public transport in Tallinn be free of fossil fuels?

**Document:** talinn_climate_plan.pdf, expected on page 23, 27

**Expected:** By 2035.

**DocChat answered:**

> Public transport in Tallinn will be free of fossil fuels by 2035 [4][1].

**Cited:** pp. 9-11, p. 27

**The PDF says (p. 23):** "...integrate public transport with other modes of transport. All rolling stock will be converted to carbon-free fuels by 2035. The next generation of public transport is electric vehicles, which are fuelled by clean energy – green electricity and hydrogen. Energy..."

**Mark:** Right

## 5. How many street lights does Tallinn have, and how many of them are LED?

**Document:** talinn_climate_plan.pdf, expected on page 32

**Expected:** About 64,000 street luminaires, of which 14,000 are LED (2020).

**DocChat answered:**

> Tallinn has approximately 64,000 street luminaires. Of these, 14,000 are LED luminaires. [1][4]

**Cited:** pp. 32-33, pp. 34-35

**The PDF says (p. 32):** "...the need for cooling. Thereby, access to district cooling becomes more important. In 2020, there will be approximately 64,000 street luminaires in Tallinn, of which 14,000 will be LED luminaires. It is planned for all old sodium luminaires to be replaced in the next decade. It is estimated that the..."

**Mark:** Right

## 6. By how much must Tallinn's transport sector cut its emissions?

**Document:** talinn_climate_plan.pdf, expected on page 23

**Expected:** By 495 kt of CO2 equivalent, or 72%.

**DocChat answered:**

> I couldn't find that in your documents.

**Cited:** nothing

**The PDF says (p. 23):** "...an overall 40% reduction in GHG emissions by 2030, the growth trend of the transport sector requires a reduction of 495 kt of CO2 equivalent or 72%. This was due to an increase in the vehicle fleet and its mileage, which has not been offset by the introduction of carbon-free fuels in..."

**Mark:** Wrong. Said "not found", but page 23 gives 495 kt, or 72%.

## 7. What energy class must Tallinn's municipal buildings reach when they are renovated?

**Document:** talinn_climate_plan.pdf, expected on page 19

**Expected:** At least energy class C.

**DocChat answered:**

> Tallinn's municipal buildings must reach at least energy class C when they are renovated [2][3].

**Cited:** pp. 4-5, pp. 19-20

**The PDF says (p. 19):** "...and residents to do the same. Actions: ⚫renovation and reconstruction of municipal buildings to at least the level of energy class C ⚫construction of new municipal buildings as low-energy and near zero-energy buildings and energy-producing buildings (e. g. solar panels..."

**Mark:** Right

## 8. What are the most important climate risks for Tallinn?

**Document:** talinn_climate_plan.pdf, expected on page 40

**Expected:** Coastal flooding and storms, heat islands, and floods caused by precipitation (medium-level risks).

**DocChat answered:**

> The most important climate risks for Tallinn are heat waves, sea level rise, storm surges, heavy rainfall, and floods due to showers. These are identified as the main climate risks affecting the city, as stated in [1] on page 40.

**Cited:** p. 40

**The PDF says (p. 40):** "...areas to floods and storms, the formation of heat islands and floods caused by precipitation are the most important medium-level risks (Figure 2). Climate risk Existing risk Future risk Time of manifestation Probability of manifestation Extent of impact Expected change in..."

**Mark:** Partly right. Lists sea level rise and storm surge, which the page 40 table rates low, and misses heat islands.

## 9. What is Porto's emissions reduction target for 2030?

**Document:** porto_climate_plan.pdf, expected on page 2, 9, 37, 38, 158

**Expected:** An 85% reduction compared with 2019.

**DocChat answered:**

> Porto's emissions reduction target for 2030 is to achieve a 85% reduction in emissions compared to the 2019 baseline. [1][2][3]

**Cited:** pp. 37-38, pp. 158-159, pp. 159-160

**The PDF says (p. 2):** "...carbon neutrality by 2030, emphasizing collective action, systemic approaches, and inclusivity. The city targets an 85% reduction in greenhouse gas (GHG) emissions from 2019 levels, with the Porto Climate Pact driving citizens and organizations (currently,..."

**Mark:** Right

## 10. How much greenhouse gas did Porto emit in 2019?

**Document:** porto_climate_plan.pdf, expected on page 2, 20, 26

**Expected:** About 937 ktCO2eq.

**DocChat answered:**

> Porto emitted 937 ktCO2eq in 2019 [1]

**Cited:** pp. 1-2

**The PDF says (p. 2):** "...including a detailed GHG baseline inventory managed by Agência de Energia do Porto (AdEPorto). In 2019, Porto emitted 937 ktCO2eq, primarily from buildings, followed closely by transports, and then waste. Unlike industrial territories, Porto's emissions from..."

**Mark:** Right

## 11. Which sectors will most of Porto's residual emissions come from in 2030?

**Document:** porto_climate_plan.pdf, expected on page 3, 112

**Expected:** Mainly transport, followed by waste.

**DocChat answered:**

> In 2030, Porto's residual emissions will most likely come from the Transport sector, with over 71,8 ktCO2eq, and the Waste sector, with over 33,9 ktCO2eq. [2][3]

**Cited:** pp. 111-112, pp. 160-161

**The PDF says (p. 3):** "...Neutrality Action Plan 3 addressed through the comprehensive portfolio of actions defined in these CCC Action Plan. Residual emissions represent 121 ktCO2eq coming mainly from transport and waste sectors. The plan emphasizes collaboration between municipal and private..."

**Mark:** Right

## 12. How many electric buses does STCP plan to acquire by 2027?

**Document:** porto_climate_plan.pdf, expected on page 88

**Expected:** 171.

**DocChat answered:**

> [1][4][5] STCP plans to acquire 171 electric buses by 2027, which is two-fifths of the current fleet. Additionally, they aim to acquire 80% of the current fleet, which is 420 units, to be powered by natural gas. Therefore, by 2027, STCP plans to have a fleet that includes 171 electric buses and 420 natural gas buses, totaling 591 buses.

**Cited:** pp. 87-88, p. 88, p. 164

**The PDF says (p. 88):** "...investment roadmap in order to enhance the quality and sustainability of its fleet. The company intends to acquire 171 electric buses over the next five years, corresponding to two-fifths of the current fleet. By 2027, the company aims to acquire 171 electric..."

**Mark:** Partly right. 171 is right. The 420 natural gas buses and the total of 591 are made up.

## 13. How many new trees and shrubs does the Porto City Park expansion add?

**Document:** porto_climate_plan.pdf, expected on page 102

**Expected:** Around 2,800.

**DocChat answered:**

> The Porto City Park expansion adds around 2,800 new trees and shrubs [1][3].

**Cited:** pp. 101-102, p. 102

**The PDF says (p. 102):** "...Neutrality Action Plan 102 • Porto City Park: The expansion of the city park (more 6 500 square meters) adds around 2 800 new trees and shrubs, in a municipal investment of over 2,6 million euros. • Oriental Park: The requalification and expansion (from 8 to 18 ha) of..."

**Mark:** Right

## 14. How much renewable electricity could LIPOR's renewable energy community supply each year?

**Document:** porto_climate_plan.pdf, expected on page 80

**Expected:** 84.6 GWh per year.

**DocChat answered:**

> LIPOR's renewable energy community could supply 84,6 GWh of renewable electricity each year. [2]

**Cited:** p. 80

**The PDF says (p. 80):** "...Climate Neutrality Action Plan 80 the city bus company, and São João Hospital. In total, 84,6 GWh of renewable electricity produced by LIPOR could be acquired from these members, with great benefits in terms of costs and GHG emissions7...."

**Mark:** Right

## 15. How many cities and regions are in the Portuguese climate neutrality network?

**Document:** porto_climate_plan.pdf, expected on page 18, 137

**Expected:** 21.

**DocChat answered:**

> The Portuguese climate neutrality network currently comprises 21 cities and regions. [3]

**Cited:** pp. 137-138

**The PDF says (p. 18):** "...with stakeholders in order to move towards a sustainable and resilient society. The network currently comprises 21 cities and regions, and its initial selection was based on all Portuguese cities and regions that applied to the "100 climate-neutral and smart cities", even..."

**Mark:** Right

## 16. How many subscribers does the Porto Climate Pact have?

**Document:** porto_climate_plan.pdf, expected on page 2, 10, 158

**Expected:** 228 institutional and 538 individual subscribers.

**DocChat answered:**

> The Porto Climate Pact has 228 institutional subscribers and 538 individual subscribers, making a total of 763 subscribers. [5]

**Cited:** pp. 10-11

**The PDF says (p. 2):** "...(GHG) emissions from 2019 levels, with the Porto Climate Pact driving citizens and organizations (currently, it has 538 individual subscribers and 228 institutional subscribers) to action and to create a large community of learning, sharing, and mutual..."

**Mark:** Partly right. Both counts are right, but 228 + 538 = 766, not 763.

## 17. What is Tampere's emissions reduction target for 2030?

**Document:** tampere_climate_plan.pdf, expected on page 3, 7, 14, 27, 79, 80, 81, 99, 103, 104, 105, 109

**Expected:** An 80% reduction compared with 1990, with the remaining 20% offset.

**DocChat answered:**

> Tampere's emissions reduction target for 2030 is an 80% reduction from the 1990 emission level while offsetting the remaining 20%. [4]

**Cited:** p. 109

**The PDF says (p. 3):** "...capita. According to current action and projections, the roadmap can take us to 73 % reduction, when the target is - 80 % by 2030. As the results obtained so far indicate, the low hanging fruit to enhance climate change mitigation have been picked. Tampere has..."

**Mark:** Right

## 18. What were Tampere's baseline emissions in 1990?

**Document:** tampere_climate_plan.pdf, expected on page 18

**Expected:** 1,300,000 t CO2e.

**DocChat answered:**

> [2] Tampere’s baseline emissions in 1990 were 1,300,000 t CO2e.

**Cited:** pp. 17-18

**The PDF says (p. 18):** "...roadmap 2030 and Climate Budget are all based on this. As seen in figure 3.2, the baseline total of emissions is 1 300 000 t CO2e, which means that the residual emissions total in 2030 should be a maximum of 260 000 t CO2e. In per capita numbers, the baseline is..."

**Mark:** Right

## 19. What share of trips in Tampere should use sustainable transport by 2030?

**Document:** tampere_climate_plan.pdf, expected on page 49, 80, 108, 119, 164

**Expected:** 69%.

**DocChat answered:**

> Tampere aims for a 69% modal share of sustainable modes of transport by 2030. [4]

**Cited:** p. 164

**The PDF says (p. 49):** "...% Mobility & transport : modal shift Action 1 & 2 3 Share of sustainable modes of transport on an autumn weekday 63 % 69 % Mobility & transport : modal shift Action 1 & 2 3.1 Cycling Targets are set for the total only Mobility & transport : modal shift Action 1..."

**Mark:** Right

## 20. What is Tampere's municipal waste recycling target for 2030?

**Document:** tampere_climate_plan.pdf, expected on page 50, 143

**Expected:** 60%.

**DocChat answered:**

> Tampere's municipal waste recycling target for 2030 is 60%. [2]

**Cited:** pp. 143-144

**The PDF says (p. 50):** "...solar energy 20 MW Waste & circular economy: Circular economy plan 10 Municipal waste recycling rate 55 % 60 % Waste & circular economy 11 Percentage of procurements involving environmental criteria of city’s all procurements Targets are yet to be..."

**Mark:** Right

## 21. By when will Tampere switch to smart outdoor lighting?

**Document:** tampere_climate_plan.pdf, expected on page 139

**Expected:** By 2025.

**DocChat answered:**

> Tampere will transition to smart outdoor lighting by 2025. [2]

**Cited:** pp. 140-141

**The PDF says (p. 139):** "...technologies can optimise energy consumption, save energy and keep costs under control. Tampere will transition to smart outdoor lighting by 2025. Increasing decentralised renewable energy production, such as solar energy and heat pumps, will cut emissions if this production replaces..."

**Mark:** Partly right. The date is right, but the cited passage does not contain it. The statement is on page 139.

## 22. How many hectares of forest does the city of Tampere own?

**Document:** tampere_climate_plan.pdf, expected on page 153

**Expected:** About 7,500 hectares.

**DocChat answered:**

> The city of Tampere owns approximately 7,000 hectares of forests in its region. [2]

**Cited:** p. 153

**The PDF says (p. 153):** "...change through regula- tion of drainage water and through a cooling effect. The forests owned by the city (about 7,500 hectares, of which about 7,000 hectares in Tam- pere) account for some 20% of all forests in the city area. The majority of city-owned forests are..."

**Mark:** Wrong. The plan says about 7,500 hectares. 7,000 is only the part inside Tampere.

## 23. How large an emissions cut will the measures in Tampere's roadmap achieve by 2030?

**Document:** tampere_climate_plan.pdf, expected on page 3, 7, 42, 80, 98, 99, 160

**Expected:** Around 73%, which falls short of the 80% target.

**DocChat answered:**

> The measures in Tampere's roadmap will achieve an emission reduction of around 73% by 2030 [1][2].

**Cited:** p. 160, pp. 165-166

**The PDF says (p. 3):** "...numbers and more than 50 % per capita. According to current action and projections, the roadmap can take us to 73 % reduction, when the target is - 80 % by 2030. As the results obtained so far indicate, the low hanging fruit to enhance climate change..."

**Mark:** Right

## 24. What net financial benefit will the city of Tampere get from the shift to sustainable transport?

**Document:** tampere_climate_plan.pdf, expected on page 165

**Expected:** EUR 66 million in 2023-2030.

**DocChat answered:**

> [1][2] The city of Tampere will get a net financial benefit of EUR 66 million from the shift to sustainable transport in 2023–2030. This benefit comes from the targeted mobility mode shift, which includes increased proceeds from public transport ticket sales and decreased car-related operating costs, along with reduced climate change and air pollution impacts.

**Cited:** pp. 164-165, p. 165

**The PDF says (p. 165):** "...to this examination, the Tampere city organisation’s net benefit from the targeted mobil- ity mode shift totals EUR 66 million in 2023–2030. The increase in costs is mainly due to the operation of public transport (EUR 63 million) and the ben- efits come from..."

**Mark:** Right
