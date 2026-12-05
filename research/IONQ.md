# IonQ, Inc. (NYSE: IONQ) Investment Research

Date: 2026-12-04
Ticker: NYSE: IONQ
Company: IonQ, Inc.
Sector / industry: Information Technology / quantum computing, networking, sensing and security platform built on trapped-ion technology, plus the SkyWater semiconductor foundry acquired in July 2026
Research status: Initial, written the day after a 10.5% fall that reversed most of a 20% rally on the December 2 NSA post-quantum cryptography advisory
Primary valuation lens: Sum of the parts at December 31, 2029: IonQ Platform revenue times an EV/Sales multiple (5x / 14x / 24x), plus SkyWater's external foundry revenue times 1.5x / 2.5x / 3.5x, plus net cash left after three years of operating losses, capex and interest income, divided by diluted shares after stock awards; undiscounted
Current stance: Avoid, neutral bias. The business is growing fast and is well funded, but the price already pays about 39x 2026 sales for the quantum platform; after $1.3 billion of cash burn and about 10% dilution, a base case that meets consensus is worth about $22.70 at end-2029, and the probability-weighted $25.43 implies -6.4% a year
Call data: `data/IONQ/2026-12-04/call.json`

Price snapshot: IonQ closed at $30.99 on 2026-12-04, down 10.5% on the day after a 20.3% gain on December 3. Using 494.2 million shares (432.5 million outstanding at October 28, 2026 from the 10-Q cover, plus 32.2 million shares issued to close the Elisity acquisition on November 3, plus 29.5 million prefunded warrants from the October offering, which convert at $0.0001), market capitalization was approximately $15.32 billion; on about 526.8 million diluted shares, counting 18.5 million RSUs, 8.4 million PSUs expected to vest and 2.8 million options at September 30 plus about 2.9 million RSUs granted to Elisity employees, it was $16.32 billion. Cash, cash equivalents and investments were $1.66 billion at September 30, 2026 and $3.65 billion pro forma for the $1.99 billion offering that closed on October 16. Debt is $65.6 million, mostly assumed with SkyWater. After an assumed $200 million fourth-quarter burn, net cash at year-end is about $3.39 billion and enterprise value on diluted shares is about $12.94 billion. The $2.12 billion warrant liability on the balance sheet is a non-cash mark on 179.1 million warrants struck at $69.46, $99.88 and $155.00, all far out of the money; it is not treated as debt. The committed price file (`data/prices/IONQ.csv`) ends at the December 3 close of $34.64; the December 4 close comes from the saved Yahoo Finance chart.

This is investment research, not personalized financial advice.

## Pitch

| Price (date) | Shares | Market cap | Net debt | EV | FY1 / FY2 EPS | FY1 / FY2 P/E | FY1 / FY2 P/FCF | FY1 / FY2 EV/EBIT |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $30.99 (2026-12-04) | 494.2M (526.8M diluted) | $15.32B ($16.32B diluted) | -$3.39B (net cash, end-2026e) | $12.94B | -$1.31 / -$1.42 (Street, adjusted) | n.m. | n.m. (2026 FCF about -$0.77B Street) | n.m. |

FY1 is 2026 and FY2 is 2027. There are no earnings to capitalize: the Street's adjusted EPS is negative in both years, and GAAP results swing by hundreds of millions of dollars a quarter on the mark-to-market of warrant liabilities (Q3 2026 net income of $564.0 million came from an $896.2 million warrant gain). The usable multiples are EV/Sales: 25.4x 2026 guidance and 14.8x 2027 consensus revenue of $874.1 million.

- **Idea:** IonQ is the largest and best-funded listed quantum company, and in 2026 it became a real revenue business by buying one: SkyWater's foundry, plus networking, sensing, space and security companies. The price, however, still capitalizes the platform at about 39x this year's sales, and three more years of losses and stock compensation consume most of the value that growth creates per share.
- **Consensus view:** The sell side is Strong Buy with a $54.28 mean target from 14 analysts, built on six record quarters, a raised 2026 guide ($505-515 million), a $1.17 billion backlog and validation from DARPA and NVIDIA. The tape uses IonQ as the liquid proxy for the quantum theme: the stock closed at $20.72 on November 20 after its CFO left, then rallied 67% in eight sessions into the NSA advisory and the launch of a 2X leveraged quantum ETF.
- **Our variant view:** Growth is not the question. Per-share value is. A base case that matches 2027 consensus, cuts the adjusted EBITDA loss from about $480 million to $80 million by 2029 and still earns a premium 14x multiple on Platform sales is worth $22.70 at end-2029, because about $1.3 billion of cash is spent and about 52 million shares are added on the way. Today's price needs that same base case valued at about 21x 2029 Platform sales. On a like-for-like basis the company did not grow in Q3: the 10-Q's pro forma revenue, with every 2026 acquisition included in both years, was $215.8 million against $217.3 million a year earlier.
- **Trigger:** Q4 2026 results and 2027 guidance around February 24, 2027, the first under the new CFO, Gary Merrill.
- **Why the opportunity exists:** Behavioral and technical. Quantum stocks trade as a theme on headlines (the NSA advisory explicitly did not require anyone to buy quantum computers), with leveraged ETFs and retail options amplifying moves, and the Street's 12-month targets anchor on the $40 October offering price rather than on per-share cash flow.

| Scenario | Value / share | Probability | Basis |
|---|---:|---:|---|
| Bear | $7.07 | 30% | Platform revenue grows about 13% a year to $440M in 2029, SkyWater shrinks to $420M, adjusted EBITDA still -$340M; Platform at 5x sales, SkyWater at 1.5x; $1.46B net cash; 607M shares |
| Base | $22.70 | 45% | Revenue tracks consensus; Platform grows about 32% a year to $700M, SkyWater holds near $510M, adjusted EBITDA -$80M in 2029; Platform at 14x, SkyWater at 2.5x; $2.06B net cash; 579M shares |
| Bull | $52.36 | 25% | Commercial quantum computing arrives: Platform grows about 50% a year to $1.05B, SkyWater $600M, adjusted EBITDA positive in 2029; Platform at 24x, SkyWater at 3.5x; $2.39B net cash; 567M shares |
| Probability-weighted | $25.43 | 100% | -17.9% total, -6.4% a year over 3 years |

Rating scale (rule in `capital/config.py`, horizon 3 years, benchmark SPY): **Own** if the probability-weighted value implies at least 15% a year, **Avoid** if below 0% a year, **Watch** in between. The rule gives Avoid at -6.4% a year, and the published stance is Avoid. The value is dated December 31, 2029, 3.07 years after the price. The stock moves to Watch below about $25.43 and to Own below about $16.72 with the forecast unchanged. The bear and base cases are both below the price; only the bull case, at 25%, is above it.

## 1. Thesis In One Page

### The Setup

IonQ looks like the winner of the pure-play quantum race, and on the evidence it is: revenue of $173.8 million in Q3 2026, up 336%, a backlog of $1.17 billion, the only trapped-ion company advanced to Stage C of DARPA's Quantum Benchmarking Initiative, a Superion 256 system headed to NVIDIA's Accelerated Quantum Research Center, and $3.65 billion of cash and investments after an October raise. The real question is not whether IonQ is the strongest company in its group. It is how much of its next decade the price already assumes, and how much of the value created by growth reaches today's shareholders after the company pays for that growth in cash and in stock.

The answer matters more here than in most growth stocks because of how IonQ funds itself. It spends about $550 million a year on stock compensation, it buys companies with shares (SkyWater partly, Elisity entirely), and it raises equity with warrants attached. The share count, including prefunded warrants, rose from 362.6 million at the end of 2025 to about 494 million in eleven months. The thesis works if revenue compounds fast enough, and the market keeps paying a high enough multiple, to outrun that dilution and the cash burn. It fails if growth settles to a normal high-growth rate while the multiple normalizes toward what fast-growing technology companies earn.

### The Core Debate

The debate is not whether quantum computing will matter. It is whether IonQ's 2026 revenue is the front edge of a large commercial quantum market, which would justify paying 25-40x sales today, or mostly a consolidation of adjacent businesses (a mature-node CMOS foundry, satellite imagery, quantum key distribution, atomic clocks, network security) whose economics deserve ordinary multiples. If the former is true, the price is reasonable and the bull case's $54 is plausible. If the latter is true, the price embeds a premium that compresses as the revenue base grows.

| Question | Bull Answer | Bear Answer | Current Read |
|---|---|---|---|
| What is the business becoming? | A vertically integrated quantum platform from foundry to computer to security, the default supplier to governments and hyperscalers | A roll-up of quantum-adjacent businesses wrapped around a research-stage computing product | Both: quantum computing is growing about 110% in 2026, but roughly 40% of revenue is now foundry |
| What is the market pricing in? | A long runway of 40%+ growth with eventual software-like margins | Today's 39x Platform multiple holding while growth slows | The base case reaches today's price only at about 21x 2029 Platform sales |
| What metric settles the debate? | Platform revenue above $120M a quarter in 2027 and a 2027 guide above $950M | Adjusted EBITDA losses stuck near $100M a quarter and more stock-funded deals | The Q4 2026 release and 2027 guide on about February 24, 2027 |
| What can go seriously wrong? | Nothing structural; $3.4B of net cash funds the plan | The premium fades and each dollar of growth costs a dollar of dilution | The cash pile prevents a crisis but not a de-rating |

### Current View

The stance is Avoid with a neutral bias and a probability-weighted value of $25.43 a share at end-2029, -6.4% a year from $30.99. The main reason to care is that IonQ is the best-capitalized company in an industry that could become very large, and its revenue, backlog and DARPA standing are real. The main reason for caution is arithmetic: at about $12.9 billion of enterprise value the platform already trades at about 39x its 2026 sales, and even a base case that meets consensus revenue and roughly halves losses each year leaves per-share value below the price by 2029. The next update trigger is the Q4 2026 release and 2027 guidance around February 24, 2027.

| Factor | Current Evidence | Signal | Why It Matters |
|---|---|---|---|
| Valuation | 25.4x 2026 revenue, 14.8x 2027 consensus; about 39x 2026 Platform sales | Bearish | Base case breaks even only at about 21x 2029 Platform sales |
| Growth | Q3 revenue +336%, Platform +127%; pro forma Q3 revenue -0.7% | Mixed | Real, but heavily acquisition-assisted; SkyWater shrinking |
| Margins | Adjusted EBITDA -$133.6M in Q3; SkyWater about 28% gross margin before D&A | Bearish | Losses widened as revenue grew; foundry mix dilutes margins |
| Balance sheet | $3.65B cash and investments pro forma; $65.6M of debt | Bullish | No solvency risk through the horizon |
| Competitive position | Only trapped-ion company in DARPA QBI Stage C; Superion 256 at NVIDIA | Mixed | Technical lead is credible but unproven commercially |
| Management / governance | CFO departed November 10; serial stock-funded M&A; $550M a year of stock pay | Bearish | Per-share discipline is the weak link |
| Estimate revisions | 2026 guide raised from $450-460M; targets cut after Q3 (Cantor, Jefferies, BofA, Craig-Hallum, Morgan Stanley) | Mixed | Revenue up, price targets down |

## 2. Company Story

### Origin And Evolution

IonQ was founded in 2015 by University of Maryland and Duke physicists to commercialize trapped-ion quantum computing, in which individual charged atoms held in electromagnetic traps serve as qubits and are manipulated with lasers. Trapped ions have long been the most accurate qubit type on a per-gate basis; the trade-off has been speed and the difficulty of scaling large numbers of ions in one machine. IonQ listed through a merger with a special-purpose acquisition company in September 2021 (it assumed 7.5 million public warrants in that deal, the last of which expired in September 2026) and for its first four years sold access to its machines through Amazon, Microsoft and Google clouds and small hardware contracts. Revenue was $2.1 million in 2021, $22.0 million in 2023 and $43.1 million in 2024.

The company changed character in 2025 and 2026. Under chairman and CEO Niccolo de Masi it bought six companies in 2025, among them id Quantique (about 86%, quantum key distribution and random-number hardware, April), Lightsynq (photonic interconnects and quantum memory, May), Capella Space (radar imaging satellites, July), Oxford Ionics (chip-based electronic control of trapped ions, September) and Vector Atomic (atomic clocks and quantum sensors, October), and raised equity with warrants attached in July 2025 ($977.2 million net) and again in October 2025. In 2026 it bought Skyloom (optical communications, January, about $191 million), Seed Innovations (software, January, $30.1 million in stock), Nexus Photonics (photonic integration, June, $76.0 million), SkyWater Technology (a U.S. semiconductor foundry, July 31, $1.94 billion) and Elisity (Zero Trust network security, November 3, about $1.3 billion in stock), and raised another $1.99 billion in October. Revenue reached $130.0 million in 2025 and is guided to $505-515 million in 2026.

What is inherited is the trapped-ion technology and the research reputation behind it, including a 99.99% two-qubit gate fidelity result in 2025. What is new is nearly everything that produces 2026's revenue: the foundry, the networking and sensing hardware, the satellites and the security software. The old assumption that IonQ is a pure bet on quantum computing no longer holds; it is now a quantum-themed technology conglomerate whose computing business is one of several lines.

### Why The Company Matters

The customer for quantum computers today is a government lab, a defense agency, a university or a large company's research group buying a machine or time on one to learn what it can do, with the hope of eventual advantage in chemistry, materials, optimization and cryptography. The problem is hard because useful machines need error rates low enough, and qubit counts high enough, to run long algorithms with error correction; no company has yet shown routine commercial advantage. IonQ's edge is gate accuracy and a roadmap that uses Oxford Ionics' electronic qubit control to put ion traps on standard chips, which SkyWater can manufacture.

The adjacent businesses matter because they sell today. Governments are moving to post-quantum cryptography: on December 2, 2026 the NSA, CISA and the Office of the National Cyber Director told national security system operators to "immediately accelerate" migration, and new national security system acquisitions must comply with post-quantum standards from January 1, 2027. IonQ sells quantum key distribution, post-quantum encryption and now Elisity's Zero Trust segmentation into that demand. SkyWater gives it a U.S.-based foundry that other quantum companies, including D-Wave and the new customer Qolab, also use. The market assigns IonQ value as the one company that spans all of these and has the cash to keep buying more.

### Key Milestones

| Year / Date | Event | Why It Matters |
|---|---|---|
| 2015 | Founded to commercialize trapped-ion quantum computing | Origin of the technical franchise |
| September 2021 | Listed through a SPAC merger | Public currency for later deals |
| April-October 2025 | Six acquisitions: id Quantique, Lightsynq, Capella Space, Oxford Ionics, Vector Atomic and a market intelligence business ($2.66B in total) | Platform becomes networking, sensing, space and computing |
| July and October 2025 | Equity raises with Series A ($99.88) and Series B ($155.00) warrants | 79.1M warrants still outstanding, marked as a $2.1B liability |
| 2025 | 99.99% two-qubit gate fidelity | Technical credibility |
| January-June 2026 | Skyloom (about $191M), Seed Innovations ($30.1M) and Nexus Photonics ($76.0M) | Optical communications, software, photonics |
| July 31, 2026 | SkyWater acquisition ($1.94B: $986.7M cash, 24.1M shares) | Adds about $500M a year of foundry revenue and a second segment |
| October 16, 2026 | $1.99B offering at $40 with 100M Series C warrants at $69.46 | Cash for the plan; another warrant overhang |
| November 3, 2026 | Elisity acquisition (32.2M shares plus up to 4.27M earnout) | Enters enterprise network security |
| November 5, 2026 | Q3 revenue $173.8M; 2026 guide raised to $505-515M; DARPA QBI Stage C | Record quarter |
| November 10-13, 2026 | CFO Inder Singh leaves; Gary Merrill (ex-Commvault CFO) named, starting December 3 | Stock fell to a $20.72 close on November 20, 71% below its May high |
| December 2-4, 2026 | NSA post-quantum advisory; stock +20.3% then -10.5% | Theme-driven volatility |

## 3. Business Model

### How The Company Makes Money

IonQ reports two segments. IonQ Platform ($90.3 million of Q3 revenue) sells quantum hardware ($52.9 million in Q3: computers such as Tempo and Superion, quantum networking and QKD equipment, atomic clocks and sensors, satellites) and quantum services ($37.4 million: maintenance, cloud access, consulting, application co-development and satellite imagery). System sales are recognized over time as control transfers, so a few large contracts can swing a quarter; one customer was 30% of total Q3 revenue. SkyWater Foundry Services ($83.5 million of external revenue for August and September) manufactures chips for others: $53.8 million of CMOS foundry revenue on mature nodes and $29.8 million of quantum foundry and advanced technology work, plus $16.7 million of intersegment work for IonQ itself.

The strategically valuable revenue is the quantum computing line, because it is the only one that could plausibly earn very high margins at scale and the only one the market pays 30x+ sales for. IonQ does not disclose it separately, but guides it to grow about 110% in 2026, and said quantum computing was about two-thirds of the new contract dollars the Platform signed in Q3. The CMOS foundry is a useful, steady business at foundry margins; the networking, sensing and space businesses are real but small and competitive; Elisity adds recurring software revenue of undisclosed size.

| Revenue Stream | Description | Q3 2026 Size | Economics | Risk |
|---|---|---:|---|---|
| Quantum hardware | Computers, networking/QKD, sensors, clocks, satellites | $52.9M | Lumpy, over-time recognition; Platform cost of revenue 55% of sales before D&A | Customer concentration; government budgets |
| Quantum services | Maintenance, cloud access, consulting, imagery | $37.4M | More recurring | Cloud access is price-competitive |
| Quantum foundry and advanced technology | Superconducting and other quantum fabrication, advanced technology development | $29.8M (two months) | Development contracts | Depends on quantum start-ups and government programs |
| CMOS foundry | Mature-node wafers for industrial, auto, defense customers | $53.8M (two months) | About 28% segment gross margin before D&A | Cyclical; customers may hesitate to use a competitor-owned fab |

### The Economic Engine

The engine is: IonQ sells quantum systems and services to governments, labs and large companies that want early access and sovereign capability; it uses the cash on its balance sheet and its stock to buy the adjacent technologies (foundry, photonics, sensing, security) that let it offer the whole stack; the revenue and backlog from those deals support the stock price, and the stock price funds the next deal and the next raise. Value per share grows only if the revenue it buys or builds earns a higher multiple than the stock it issues to get it, and if operating losses shrink before the cash runs down. The weak link is that second condition. Adjusted EBITDA loss widened from -$48.9 million in Q3 2025 to -$133.6 million in Q3 2026 even as revenue quadrupled, and stock compensation doubled to $146.9 million a quarter.

### Unit Economics / Customer Economics

Customer-level economics are not disclosed and would mislead if they were, because the customer base is a handful of large system buyers plus many small cloud and services users. What replaces them is segment margin. In Q3, the Platform segment had cost of revenue of $49.5 million on $90.3 million (45% gross margin before D&A and stock pay) and spent $92.6 million on R&D, producing a segment operating loss of $105.6 million after $53.9 million of D&A. SkyWater had cost of revenue of $72.1 million on $100.3 million including intersegment work (28% before D&A), and $73.8 million of D&A, much of it acquisition amortization. Neither segment is near profit; the Platform's gross margin is respectable for hardware but far from software.

## 4. Products, Segments, And Moat

### Product / Segment Breakdown

The Platform creates the multiple and SkyWater creates much of the revenue growth. A dollar of SkyWater's CMOS revenue is worth perhaps 2-3x sales to an acquirer (IonQ paid about $1.94 billion for a business running at roughly $500-600 million of revenue including intersegment work); a dollar of quantum computing revenue is being valued by the market at several times that. That is why this report values the two separately.

| Product / Segment | Role In Thesis | Economics | Evidence | Risk |
|---|---|---|---|---|
| Quantum computing (Tempo, Superion 256, cloud access) | The option the market pays for | Hardware margins today; software-like only at scale | Guided +110% in 2026; two-thirds of Q3 Platform bookings; DARPA Stage C; NVIDIA AQRC order | Commercial advantage not yet shown; competing modalities |
| Networking, QKD, PQC, Elisity security | Sells into the post-quantum migration now | Mixed hardware and software | $8.2M Congruity360 contract; 100+ Elisity deployments | Incumbent network-security vendors own the budget |
| Sensing, clocks, space (Vector Atomic, Capella) | Government revenue; diversification | Contract-driven | $28M DARPA clock contract with a $30M option | Small, competitive, budget-dependent |
| SkyWater Foundry Services | Revenue base and manufacturing control | About 28% gross margin before D&A | $83.5M external revenue in two months | Mature-node cyclicality; customer conflicts |

### Competitive Position

In quantum computing, IonQ competes with IBM and Google (superconducting, with far larger research budgets and their own clouds), Quantinuum (trapped ions, the most direct technical rival, backed by Honeywell), neutral-atom companies such as QuEra, Atom Computing and Pasqal, photonic companies such as PsiQuantum and Xanadu, and listed peers Rigetti and D-Wave. Its advantage is accuracy, a full product line from desktop-sized to data-center systems, and the balance sheet to buy what it lacks. Where it can lose is the race to a fault-tolerant machine: if superconducting or neutral-atom systems reach useful error-corrected scale first, trapped-ion accuracy matters less. Intel's roughly $2.3 billion purchase of Classiq in November shows large chip companies moving into the software layer.

In security, the competitive truth is less favorable. The December 2 advisory does not direct agencies to buy quantum hardware or quantum key distribution; NIST's post-quantum algorithms run in software on existing equipment, and the migration budget will flow mostly to incumbent network, identity and security vendors. Elisity gives IonQ a seat in that market, not a lead. In foundry, SkyWater is a niche U.S. foundry; its quantum work is a genuine differentiator, but its CMOS business competes on price with larger mature-node fabs.

### Moat Assessment

The moat is strongest in trapped-ion technical know-how and in the combination of a domestic foundry with quantum design, weaker in every commercial line, and the market may be overrating it because the stock's multiple treats acquired revenue as if it carried the computing franchise's optionality. A real moat would show up as rising gross margin, pricing power on systems, or growing share of government quantum budgets; so far it shows up as backlog ($1.17 billion) and program selections (DARPA Stage C), which are necessary but not sufficient.

| Possible Moat | Evidence For | Evidence Against | Current Read |
|---|---|---|---|
| Technology / IP | 99.99% two-qubit fidelity; Oxford Ionics chip-based control; DARPA Stage C | Rivals in other modalities progressing; no commercial advantage yet | Real but contested |
| Scale and capital | $3.65B cash and investments pro forma | Funded by dilution; rivals backed by IBM, Google, Honeywell | Real for a pure play, small versus big tech |
| Manufacturing control | SkyWater U.S. foundry with quantum process lines (SC250, SP90) | Foundry margins are low; customers may prefer a neutral fab | Strategic, not yet economic |
| Switching costs | On-premise systems with multi-year service | Early buyers are buying to learn, not to lock in | Weak |
| Government relationships | DARPA QBI Stage C, AFRL networking funding, DARPA clock contract | Budgets are lumpy and political | Moderate |

## 5. Financial Snapshot

The pattern is a company whose revenue has compounded quickly, mostly by acquisition since 2025, while losses have compounded even faster. The one number to remember is that adjusted EBITDA losses, which exclude stock compensation, nearly tripled year on year in Q3 2026 (to -$133.6 million) even though revenue rose 4.4x; operating leverage has not yet appeared.

### Historical Financials

| $m except per-share / ratio data | FY2023 | FY2024 | FY2025 | TTM to Sep 2026 |
|---|---:|---:|---:|---:|
| Revenue | 22.0 | 43.1 | 130.0 | 380.4 |
| Operating income | -157.8 | -232.5 | -633.7 | -1,270.5 |
| Operating margin | -716% | -540% | -487% | -334% |
| Net income | -157.8 | -331.6 | -510.4 | 255.6 |
| Stock-based compensation | 69.7 | 106.9 | 312.0 | about 524 |
| Operating cash flow | -78.8 | -105.7 | -283.2 | -644.8 |
| Capex | 13.7 | 18.0 | 16.4 | 43.7 |
| Free cash flow | -92.5 | -123.7 | -299.6 | -688.5 |
| Shares outstanding at period end | n.a. | n.a. | 362.6M | 408.9M (494.2M incl. Oct-Nov issuance) |

Sources: SEC XBRL facts in `data/sec/facts/IONQ.csv` (10-K filings and the Q3 2026 10-Q, accession 0001193125-26-449829). TTM net income is positive only because Q4 2025 earned about $753.6 million (FY2025 -$510.4 million less nine-month 2025 -$1,264.0 million), almost all of it from warrant marks; nine-month 2026 net income was -$498.4 million even after a $304.7 million warrant gain and a $154.2 million tax benefit; TTM stock compensation is approximate (nine months 2026 of $417.3 million plus Q4 2025 implied by the FY2025 total).

### Latest Period

Q3 2026 revenue was $173.8 million against $39.9 million a year earlier. Two months of SkyWater contributed $83.5 million of external revenue; the Platform contributed $90.3 million, up 127%. For the nine months, Platform revenue was $235.0 million against $68.1 million, up 245%, with the 2025 acquisitions still inflating the comparison. GAAP operating loss was $433.1 million, including $127.6 million of D&A (largely acquisition amortization), $146.9 million of stock compensation and $42.7 million of acquisition costs. Adjusted EBITDA was -$133.6 million and adjusted EPS -$0.29, both better than consensus according to the company. Remaining performance obligations more than doubled to $1.17 billion, about half recognizable in twelve months; IonQ conformed SkyWater's backlog to its own policy, which includes unfunded government orders.

The 10-Q's pro forma note is the most telling number in the filing. With every 2026 acquisition treated as owned from January 1, 2025, Q3 revenue was $215.8 million in 2026 against $217.3 million in 2025: flat. Subtracting reported revenue implies SkyWater's quarterly revenue fell from roughly $165-170 million to about $125 million, about 25%, while the Platform grew. The 10-Q does not give SkyWater's standalone figures, so this is an inference, but it means the foundry is a shrinking base, not a growth engine.

Management raised 2026 revenue guidance to $505-515 million from $450-460 million. The midpoint implies Q4 revenue of about $191.5 million. With a full quarter of SkyWater likely contributing about $125 million of external revenue, that leaves Platform revenue of roughly $65-70 million in Q4, below Q3's $90.3 million, which suggests either conservatism or that Q3 included lumpy system recognition. The Q4 print will show which.

### Balance Sheet And Capital Structure

Cash is excess, not operating, and debt is trivial, so there is no solvency question through 2029 even in the bear case. The capital-structure issues are dilution and the warrant overhang. The 29.5 million prefunded warrants from October are economically shares and are counted. The 179.1 million out-of-the-money warrants would bring in about $17.2 billion of cash if all were exercised, and would add 36% to the share count; they matter only in a bull case well beyond 2029. Goodwill and intangibles of $4.37 billion are 56% of total assets and will face impairment tests if the acquired businesses underperform.

| $m except per-share / ratio data | Sep 30, 2026 | Notes |
|---|---:|---|
| Cash and equivalents | 209.5 | Plus $7.6M restricted |
| Short-term investments | 788.5 |  |
| Long-term investments | 664.5 |  |
| October 2026 offering, net | 1,990.0 | Closed October 16 |
| Debt | 65.6 | SkyWater VIE real-estate loan and assumed debt |
| Warrant liabilities | 2,124.2 | Non-cash fair value; not debt |
| Net cash, pro forma | 3,586.8 | About 3,386.8 at end-2026 after an assumed Q4 burn |
| Goodwill and intangibles | 4,367.2 | 56% of total assets of $7,853.0M |
| IonQ stockholders' equity | 4,990.4 | Before the October raise and Elisity |
| Shares | 408.9M | 494.2M including Oct-Nov issuance and prefunded warrants; 526.8M diluted |

## 6. Quality Of Earnings

Reported earnings are not a usable measure of anything, for three reasons. First, warrant liabilities are marked to market through the income statement, so GAAP net income moves inversely to the stock price: Q3 2026 showed $564.0 million of profit because the stock fell and the warrants lost value, while Q3 2025 showed a $1.05 billion loss because the stock rose. Second, acquisition accounting adds large amortization charges ($127.6 million of D&A in Q3) and one-time deal costs ($42.7 million). Third, the Q3 tax line was a $141.7 million benefit from releasing valuation allowances against acquired deferred tax liabilities, not an operating gain.

The company's adjusted EBITDA strips all of those, but it also strips stock compensation, which is the biggest real cost IonQ has. Stock compensation was $417.3 million in the first nine months of 2026, more than total revenue of $318.5 million. It is paid in shares rather than cash, but it is paid: the share count rises every quarter and per-share value falls with it. For valuation this report uses adjusted EBITDA for the cash path and models the stock compensation explicitly as new shares, rather than adding it back.

Cash flow confirms the losses are real. Operating cash flow was -$570.3 million in nine months, with working capital (prepaid expenses and contract assets up $173.6 million) adding to the burn. Capex was only $34.9 million because SkyWater was owned for two months; a full year of foundry ownership will lift it. Revenue recognition on systems is over time and judgment-heavy, and one customer accounted for 30% of Q3 revenue, so quarterly revenue can move on the timing of a single contract. The verdict: revenue is real but lumpy and partly acquired; earnings are noisy to the point of being meaningless; cash losses are understated by the adjusted figures because stock pay is the main currency.

| Issue | Evidence | Why It Matters | Current Read |
|---|---|---|---|
| Warrant marks | +$896.2M gain in Q3 2026; -$881.8M loss in Q3 2025 | GAAP EPS meaningless | Ignore GAAP net income |
| Stock compensation | $417.3M in 9M 2026, more than revenue | The real cost of growth, paid in dilution | Model as shares |
| Acquisition amortization and costs | D&A $127.6M and deal costs $42.7M in Q3 | Inflates GAAP losses | Excluded from cash path |
| Customer concentration | One customer 30% of Q3 revenue | Quarter-to-quarter swings | Watch Q4 Platform revenue |
| Unfunded backlog | RPO includes unfunded government orders | Backlog overstates certainty | Haircut mentally |

## 7. Forward Projections And Scenario Model

### Analyst Expectations And Guidance

Consensus source: StockAnalysis (S&P Global Market Intelligence and TipRanks), page last updated November 8, 2026, captured December 5, 2026. Fiscal year basis: calendar. Estimate basis: revenue as reported; EPS non-GAAP adjusted.

Consensus assumes 2026 revenue of $510.5 million (range $509.8-515.2 million, essentially the guidance), rising 71% to $874.1 million in 2027, with adjusted EPS of -$1.31 in 2026 and -$1.42 in 2027 and free cash flow of about -$766 million in 2026. Most of the 2027 increase is arithmetic: a full year of SkyWater adds roughly $290 million of external revenue over its five months in 2026, leaving about 25-35% organic growth for the Platform. That is reasonable. What consensus does not show is a path to profit; adjusted losses per share are expected to widen in 2027.

| Fiscal Year | Revenue Consensus | YoY Growth | EPS Consensus (adjusted) | FCF Consensus |
|---|---:|---:|---:|---:|
| FY2026E | $510.5M | +293% | -$1.31 | -$766M |
| FY2027E | $874.1M | +71% | -$1.42 | not shown (Pro) |

### Estimate Revision Trend

Revenue estimates went up and price targets went down. Guidance rose from $450-460 million to $505-515 million on November 5, yet within days Bank of America cut its target from $60 to $50, Cantor from $70 to $60, Craig-Hallum from $60 to $50, Jefferies from $80 to $65 and Morgan Stanley from $49 to $43. The pattern suggests analysts accept the revenue but are lowering the multiple and absorbing the dilution from the $40 offering and the Elisity deal.

### Forecast Logic

The forecast separates the two segments because they deserve different multiples. SkyWater's external revenue starts from a run rate near $500 million (about $125 million a quarter) after falling about 25% year on year: it keeps shrinking to $420 million in the bear, holds near the run rate at $490-510 million in the base, and grows to $600 million in the bull as quantum foundry work offsets CMOS. The Platform starts from about $301.5 million in 2026 (the guide midpoint less roughly $208.5 million of SkyWater revenue) and grows 13% / 32% / 50% a year to 2029 by case. Adjusted EBITDA losses narrow from about -$480 million in 2026 to -$340 million / -$80 million / +$60 million in 2029. Cash flow adds interest earned on the cash pile (3.5%) and subtracts capex of $150-190 million a year (the foundry needs it) and $90-180 million a year of working capital, integration and severance; in the first nine months of 2026 those items cost about $297 million. Shares rise by stock awards (about 13-28 million a year, more in cases with lower prices) and by the Elisity earnout in the base and bull.

### Scenario Projections

| Case | 2029 Revenue | Platform / SkyWater | 2029 Adj. EBITDA | Cash Used 2027-29 | 2029 Net Cash | Multiples (Platform / SkyWater) | 2029 Shares | Value |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Bear | $860M | $440M / $420M | -$340M | $1.93B | $1.46B | 5x / 1.5x | 607M | $7.07 |
| Base | $1,210M | $700M / $510M | -$80M | $1.32B | $2.06B | 14x / 2.5x | 579M | $22.70 |
| Bull | $1,650M | $1,050M / $600M | +$60M | $0.99B | $2.39B | 24x / 3.5x | 567M | $52.36 |

### What The Current Price Implies

At $30.99, valuing SkyWater at 2.5x a $500 million run rate and netting $3.39 billion of cash, the market pays about $11.7 billion for a Platform with about $301.5 million of 2026 revenue: about 39x sales. Rolled forward on the base case, today's price is reached in 2029 only if the market then pays about 20.9x 2029 Platform sales of $700 million, for a business growing about 30% a year and still losing money before stock compensation. That is not impossible for a category leader, but it is above where fast-growing infrastructure software trades and assumes the quantum premium survives three more years of slower growth.

### Projection Takeaway

The model's message is that growth alone does not rescue the stock. The base case more than doubles revenue from 2026 to 2029 and cuts the adjusted EBITDA loss by about 83%, and still loses value per share, because the cash burn ($1.3 billion) and dilution (about 10%) offset most of the revenue gain while the multiple falls from about 39x to 14x. The bull case needs both faster growth and a multiple that stays high.

### Business-Model Specific Projection Notes

Three items are left out. Strategic investments of $150.5 million at cost would add about $0.27 a share. Future acquisitions are not modeled; IonQ's history says there will be more, paid partly in stock, and they will add revenue and shares in proportions this model cannot predict. The 179.1 million warrants never reach their strikes by 2029 in any case; in the bull's 2036 row the Series C and Series A warrants are exercised for about $10.5 billion.

## 8. Management, Governance, And Capital Allocation

Niccolo de Masi has been chairman and CEO through the transformation, and the record is one of fast, aggressive capital deployment: eleven acquisitions since the start of 2025, three warrant-laden equity raises, and a share count that rose from 362.6 million at the end of 2025 to about 494 million (including prefunded warrants) eleven months later. Each step can be defended on its own: the October 2026 raise at $40 was about 29% above today's price and bought years of runway, and SkyWater gives IonQ manufacturing control no rival pure play has. Taken together they show a management team that treats its stock as a currency to be spent while the market values it highly. That can be a good strategy for shareholders if the stock is overvalued, but it means the per-share result depends on the price of what is bought, not on how much revenue is added.

Stock compensation is the governance item that matters most. It ran $417.3 million in the first nine months of 2026, more than total revenue of $318.5 million, and new hires keep adding to it. The incoming CFO's package (8-K filed November 13) includes $7 million of time-vested RSUs, $18 million of target PSUs that can vest up to 200%, and a $15 million make-whole award, for a CFO of a company with about $500 million of revenue. Elisity's employees receive about $100 million of RSUs on top of the 32.2 million closing shares. Nothing in the disclosures caps annual dilution.

The CFO transition itself is a modest flag. Inder Singh, who presented the Q3 results on November 5 and raised guidance, left the role on November 10, five days later; the 8-K gives no reason, although Merrill's offer letter is dated November 8, which suggests the change was planned for some days. Gary Merrill, formerly CFO and chief commercial officer of Commvault, started on December 3. His first set of numbers will be the Q4 release and 2027 guidance, which makes that print more informative than usual: a new CFO has an incentive to set guidance he can beat.

## 9. Market Debate And Variant Perception

### What Bulls Believe

Bulls believe IonQ is the category winner in a technology that will become as important as AI, that its accuracy lead and the Oxford Ionics chip-based roadmap put it ahead in the race to fault tolerance, and that owning a foundry and a security business makes it the only company that can sell a government a complete quantum capability. They point to $3.65 billion of cash, a backlog that doubled to $1.17 billion, DARPA Stage C and NVIDIA's on-premise order as proof the technology is being chosen by sophisticated buyers. The December 2 advisory, in this view, moves the post-quantum security market forward by years.

### What Bears Believe

Bears believe the revenue growth is bought, that the computing business is still a research market sold to governments, and that a company spending more on stock compensation than it earns in revenue cannot create per-share value. They note that quantum stocks have repeatedly round-tripped on headlines, that IonQ closed 71% below its $72.07 May high on November 20 ($20.72) before the December rally, and that the October offering added 100 million more warrants to an already large overhang.

### What The Market May Be Missing

Both sides argue about the technology, and the per-share arithmetic gets less attention. Even granting the bull's technology view, the stock needs revenue to outgrow both the cash burn and the dilution at a multiple that holds near today's. The base case shows how demanding that is: revenue more than doubles by 2029 and losses fall by about 83%, yet value per share falls 27%, because the platform's multiple drops from about 39x to 14x as growth slows from over 100% to about 30%. The market may also be missing how little of the post-quantum mandate flows to quantum hardware: the NIST algorithms are software, and the advisory did not tell anyone to buy quantum computers or QKD links.

### Prior Research And Public Debate

The sell side remains broadly positive (11 Strong Buy, 1 Buy, 2 Hold per S&P Global), with targets from $40 to $70; the latest round of changes after Q3 were all cuts. Commentary around the December rally (Chip Dispatch, TradingNews) noted that the advisory creates no direct demand for quantum computers and that a leveraged quantum ETF launched the same day. This report found no prior coverage in this repository; the closest comparisons are the pre-profitability growth names (GENI) and the pre-commercial developers (SMR), and IonQ sits between them: real revenue, but valued on optionality.

## 10. Bull Case

The bull case is that Superion 256 and its successors give customers measurable advantage on chemistry and optimization problems by 2028, turning quantum computing from a research purchase into a production one. Platform revenue then grows about 50% a year to $1.05 billion in 2029, with computing the majority. SkyWater's quantum foundry work grows as other quantum companies scale, offsetting the CMOS decline and lifting external revenue to $600 million. Operating leverage appears: adjusted EBITDA turns positive at $60 million in 2029, so only about $0.99 billion of cash is used in three years. The market, seeing a profitable category leader growing 50%, pays 24x Platform sales and 3.5x for the foundry. Value at end-2029 is $52.36, about 19% a year, still below the $69.46 Series C strike. This case requires both the technology milestone and the multiple; either alone is not enough. Weight: 25%.

## 11. Bear Case

The bear case is that quantum computing stays a government-and-research market through 2029. System sales flatten after the 2026 deliveries and Platform revenue grows only about 13% a year to $440 million, much of it networking, sensing and services. SkyWater's external revenue keeps falling, to $420 million, as CMOS customers leave and some avoid a fab owned by a would-be competitor. Losses narrow slowly to an adjusted EBITDA of -$340 million in 2029, consuming $1.93 billion of cash, and stock awards add about 80 million shares at lower prices. The quantum premium fades: the market values the Platform at 5x sales and the foundry at 1.5x, ordinary multiples for subscale hardware and a mature-node fab. Value at end-2029 is $7.07. The $1.46 billion of remaining cash (about $2.40 a share) is the floor in this case; the company is not in distress, just priced as a conglomerate. Weight: 30%.

## 12. Base Case

The most likely outcome is that IonQ executes roughly as the Street expects and the stock still underperforms. Revenue reaches $890 million in 2027, slightly above the $874 million consensus, and $1.21 billion in 2029, with the Platform growing about 32% a year to $700 million on system sales, DARPA work, networking and security, and SkyWater holding near its current run rate at $510 million. Adjusted EBITDA losses shrink from about -$480 million in 2026 to -$400 million, -$250 million and -$80 million. About $1.3 billion of cash is used, leaving $2.06 billion. Stock awards and 2.1 million earnout shares bring diluted shares to 579 million. The market pays 14x Platform sales, a clear premium to high-growth infrastructure software for the quantum option but well below today's 39x, and 2.5x for the foundry. Value at end-2029 is $22.70, about -9.6% a year. Weight: 45%.

## 13. Valuation

### Current Multiples

| Metric | Value | Basis |
|---|---:|---|
| EV / 2026 revenue (guide midpoint) | 25.4x | EV $12.94B on 526.8M diluted shares, end-2026e net cash |
| EV / 2027 consensus revenue | 14.8x | $874.1M |
| Implied EV / 2026 Platform revenue | about 39x | SkyWater at 2.5x a $500M run rate |
| Own EV/Sales history | median 108.8x, p10 41.9x (57 months) | `python3 -m capital.multiples IONQ`; pre-SkyWater, tiny revenue base |
| SIC 737x peer median EV/Sales | 5.1x | 15 software and services names |
| Quantum peers' own EV/Sales p25 | RGTI 6.8x, QBTS 18.6x | Monthly history; both sub-$100M revenue |
| P/E, P/FCF | n.m. | Losses; GAAP earnings distorted by warrant marks |

Trailing EV/Sales is 34.0x on TTM revenue of $380.4 million (the multiples tool shows 36.9x at the December 3 price), already below the bottom decile of IonQ's own history, but that history was measured on revenue of $2-130 million and is not a guide to a $500 million business. The relevant reference is what fast-growing technology companies earn once revenue passes $1 billion: Palantir trades at 54.5x but is highly profitable; most growth software trades at 5-10x.

### Primary Valuation Framework

The framework is a sum of the parts at end-2029, because the two segments have different economics and an acquirer or the market would price them differently. The Platform exit multiples (5x / 14x / 24x 2029 sales) are set against three anchors: the SIC peer median of 5.1x (the bear treats the Platform as ordinary hardware and services), the pricing of high-growth platforms with a long option (the base), and a multiple close to what the market pays today for the category leader growing 50% (the bull). The base's 14x is above the peer median and the peers' 75th percentile; the reason is that IonQ remains the scarce listed way to own quantum computing, and that premium is unlikely to disappear in three years. SkyWater's 1.5x / 2.5x / 3.5x brackets where mature-node foundries trade and sits below what IonQ paid (about 3.9x a $501 million external run rate, or about 3.2x including intersegment work), a price set when IonQ's stock was far higher and paid partly in it.

### Scenario Valuation

| Case | Platform EV | SkyWater EV | Net Cash | Shares | Value / Share | Weight |
|---|---:|---:|---:|---:|---:|---:|
| Bear | $2.20B | $0.63B | $1.46B | 606.8M | $7.07 | 30% |
| Base | $9.80B | $1.28B | $2.06B | 578.9M | $22.70 | 45% |
| Bull | $25.20B | $2.10B | $2.39B | 567.1M | $52.36 | 25% |
| Weighted | | | | | $25.43 | 100% |

Sensitivity on the base: Platform at 10x / 14x / 18x / 24x 2029 sales gives $17.86 / $22.70 / $27.54 / $34.79. The base equals today's price at about 20.9x. Moving 10 points of weight from the bear to the base gives about $27.00, still below the price.

### Reverse Valuation

At $30.99 the market is underwriting something close to the base case's operating path valued at about 21x 2029 Platform sales, or the bull's growth at about 13x. Put differently, it expects either the quantum premium to persist almost intact through three years of decelerating growth, or growth well above consensus. Neither is unreasonable for a leader in a new category, but together they leave no margin of safety, and the expected value across outcomes is below the price.

## 14. Catalysts

The hard catalyst is the Q4 2026 release and 2027 guidance, expected around February 24, 2027 (IonQ reported FY2025 on February 25, 2026). It will show the first full quarter of SkyWater, how much of Q3's Platform revenue was lumpy system recognition (the 2026 guide implies Q4 Platform revenue of only about $65-70 million), and the new CFO's view of 2027 losses and stock compensation. A 2027 guide at or above $950 million with a narrower loss would move weight toward the bull; below $820 million toward the bear.

The second dated event is January 1, 2027, when new acquisitions of U.S. national security systems must comply with post-quantum standards. It tests whether the mandate produces orders IonQ can disclose for its security products. Softer catalysts are the Superion 256 delivery to NVIDIA, DARPA Stage C milestones, further acquisitions (likely, and likely partly in stock), and supply from acquisition shares, including 34.58 million shares held by selling stockholders that were registered for resale on November 13.

| Catalyst | Timing | What It Proves | Value Impact |
|---|---|---|---|
| Q4 2026 results and 2027 guide | About February 24, 2027 | Organic growth, loss trajectory, stock-pay plans under new CFO | Guide ≥$950M: about +$3; <$820M: about -$1.6 |
| CNSA 2.0 procurement deadline | January 1, 2027 | Whether PQC mandate becomes IonQ orders | Small near term |
| Superion 256 at NVIDIA; DARPA Stage C | 2027 | Technical credibility at 256 qubits | Supports or undermines bull multiple |
| Acquisition share resales | Ongoing | Supply overhang | Technical |

## 15. Risks And Red Flags

The biggest risk to this call is that it is wrong about the multiple, not the business. Quantum stocks are driven by theme flows, and a single strong demonstration, a large hyperscaler order, or a takeover bid could hold the Platform multiple above 25x for years, in which case the stock compounds despite the dilution. The second risk is that the Series C warrants, struck at $69.46, become a source of cash rather than a ceiling if the stock runs: exercise would bring in $6.9 billion. Both are captured in the bull case at a 25% weight.

On the company's side, the red flags are the CFO's departure five days after a guidance raise, a foundry whose revenue appears to be shrinking about 25% a year, stock compensation that exceeds revenue, a pattern of stock-funded acquisitions, a 30% single-customer concentration in Q3, $4.37 billion of goodwill and intangibles that will be tested for impairment, and a backlog that includes unfunded government orders. The 10-Q's Item 4 also cites material weaknesses in internal control previously identified at SkyWater, including in its revenue accounting process, which IonQ is remediating; SkyWater will be excluded from IonQ's 2026 control assessment as a recent acquisition.

| Risk | Mechanism | Signal |
|---|---|---|
| Multiple holds or rises | Theme flows, leveraged ETFs, a breakthrough | Stock above $40 at quarter ends |
| More dilutive M&A | Stock as currency | Another all-stock deal above $1B |
| Lumpy revenue | Over-time system recognition; one customer 30% | Q4 Platform revenue below $65M |
| Goodwill impairment | Acquired businesses underperform | Impairment charge in a 10-K |
| Management turnover | CFO left November 10 | Further executive departures |

## 16. What Would Change My Mind

- More bullish: a price below about $25.43 (Watch) or $16.72 (Own) with the forecast unchanged.
- More bullish: 2027 guidance at or above $950 million with organic Platform growth disclosed above 50%, or any 2027 quarter with Platform revenue above $120 million.
- More bullish: stock compensation below $100 million a quarter, an adjusted EBITDA loss below $70 million a quarter in 2027, or SkyWater external revenue growing again year on year.
- More bearish: 2027 guidance below $820 million, another all-stock acquisition above $1 billion, or an equity raise below $30.
- More bearish: Superion 256 or DARPA Stage C delays, or SkyWater external revenue below $110 million a quarter.

## 17. Pre-Mortem And Kill Criteria

If this Avoid call is wrong in three years, the likeliest story is that quantum computing crossed into commercial advantage faster than modeled: Superion systems sold to hyperscalers, national labs and sovereign buyers, Platform revenue grew 60%+ a year, and the market kept paying 30x+ sales, so the stock compounded while burning cash. The early signal would be Platform revenue above $120 million in a 2027 quarter or a 2027 guide at or above $950 million. A second story is that theme flows overwhelmed fundamentals: the stock ran above the $69.46 Series C strike, the warrants were exercised for about $6.9 billion, and the cash funded growth without further low-priced dilution; the signal is the stock above $50 at a quarter end and warrant exercises in a 10-Q. A third is a takeover by a hyperscaler, defense prime or chip company for the IP, foundry and cash, signaled by a 13D, a large strategic stake or reported talks. A fourth is early operating leverage under the new CFO, with stock compensation and integration costs cut and adjusted EBITDA positive in 2028; the signal is a quarterly adjusted EBITDA loss below $70 million or stock pay below $100 million a quarter in 2027.

| Kill Criterion | Check By |
|---|---|
| FY2027 revenue guidance at or above $950M (midway between the base's $890M and the bull's $980M) | 2027-03-31 |
| IonQ Platform segment revenue above $120M in any quarter reported in 2027 (base averages $100M, bull about $117M) | 2027-11-30 |
| Adjusted EBITDA loss below $70M in any quarter reported in 2027 (base about -$100M, bull about -$83M) | 2027-11-30 |
| IONQ closes above $40 (the October offering price) at two consecutive quarter ends without an equity raise | 2027-12-31 |

## 18. Monitoring Checklist

| Event / Metric | Bullish Signal | Bearish Signal | Source |
|---|---|---|---|
| Platform segment revenue | Above $100M a quarter and rising | Below $70M | 10-Q segment note |
| Quantum computing growth | Disclosed and above 50% | Not disclosed or decelerating below 50% | Releases, calls |
| Adjusted EBITDA | Loss below $80M a quarter | Loss above $130M | Releases |
| Stock compensation | Below $100M a quarter | Above $150M | Cash flow statement |
| Share count | Rising under 3% a year | Rising over 8% a year | 10-Q/10-K cover |
| RPO | Above $1.5B with funded share disclosed | Flat or falling | 10-Q revenue note |
| M&A | Cash deals at modest size | All-stock deals above $1B | 8-Ks |
| SkyWater external revenue | Above $135M a quarter and growing year on year | Below $110M | 10-Q segment and pro forma notes |

## 19. Conclusion

IonQ is the best-funded listed quantum company, and its 2026 results are real: $510 million of guided revenue, a $1.17 billion backlog and $3.4 billion of net cash. The stance is still Avoid, with a probability-weighted value of $25.43 at end-2029 against $30.99 today, -6.4% a year. The main reason is that the price already pays about 39x this year's sales for the quantum platform, and even a base case that meets consensus and cuts losses by more than 80% is worth about $22.70 after three years of cash burn and stock-funded dilution; on a like-for-like basis Q3 revenue was flat because the acquired foundry is shrinking.

The main risk is that the quantum premium proves durable and the bull case's 24x multiple and 50% growth arrive together, which is worth $52.36. The next trigger is the Q4 2026 release and 2027 guidance around February 24, 2027, the first under the new CFO. The call moves to Watch below about $25.43 and to Own below about $16.72 if the forecast holds.

## 20. Sources

### Primary / Company

- IonQ Form 10-Q for the quarter ended September 30, 2026, accession 0001193125-26-449829 (`data/IONQ/2026-12-04/sources/10q-q3-2026.htm.gz`): balance sheet, segment note 22, revenue note 16, warrants note 14, subsequent events note 23, business combinations note 3.
- Form 8-K filed November 5, 2026, accession 0001193125-26-449779: Elisity closing (Items 2.01, 3.02) and Q3 2026 release (exhibit 99.1) and Elisity release (exhibit 99.2).
- Form 8-K filed October 16, 2026, accession 0001193125-26-424230, and 424B5 prospectus supplement filed October 14, 2026, accession 0001193125-26-421074: offering of 20.5M shares, 29.5M prefunded warrants and 100M Series C warrants at $69.46.
- Form 8-K filed November 13, 2026, accession 0001193125-26-461016: CFO appointment and a resale prospectus supplement for 34.58M shares held by selling stockholders.
- SEC XBRL facts: `data/sec/facts/IONQ.csv`; earnings calendar: `data/calendar/earnings.csv`.

### Market Data / Ownership / Sentiment

- Prices: `data/prices/IONQ.csv` (through December 3, 2026; 52-week high close $72.07 on May 29, low close $20.72 on November 20) and `sources/yahoo-chart-IONQ-2026-12-04.json` (December 4 close $30.99).
- Consensus: StockAnalysis (S&P Global, TipRanks), page updated November 8, 2026, captured December 5, 2026 (`sources/stockanalysis-forecast-2026-12-05.md`).
- News: Crypto Briefing, Unusual Whales, TradingNews, Chip Dispatch, MarketBeat and Benzinga, December 3-4, 2026 (`sources/news-excerpts-2026-12-05.txt`).
- Multiples: `python3 -m capital.multiples IONQ`, `RGTI`, `QBTS` (monthly prices captured December 5, 2026).

### Industry / Competition / Regulation

- NSA, CISA and Office of the National Cyber Director joint advisory on post-quantum cryptography, December 2, 2026, as reported in the news excerpts; CNSA 2.0 procurement requirement from January 1, 2027.

### Prior Debate

- Sell-side target changes after Q3 2026 (Bank of America, Cantor Fitzgerald, Craig-Hallum, Jefferies, Rosenblatt via TipRanks; Morgan Stanley via MarketBeat).

### Access Limits

StockAnalysis forecast detail beyond 2026 is behind a paywall; the 2027 revenue and EPS figures are the page's headline numbers. IonQ does not disclose quantum computing revenue separately, Elisity's revenue, or the funded share of its backlog. The earnings call transcript was not read. Full-year 2026 stock compensation and Q4 cash burn are estimates.
