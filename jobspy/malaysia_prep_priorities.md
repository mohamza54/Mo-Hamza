# Malaysia job prep and priorities

## Screening-question filter

The updated filter keeps 53 of the 80 raw search results whose titles match one of the target role families, and removes 27. The excluded set includes unrelated results such as Citi's billing-operations VP, Oracle's sales representative and data-center program-manager listings, Thomson Reuters' sales executive, and Burberry's store-operations coordinator.

It also excludes these eligibility-related listings:

- [Scrum Master — Seedflex](https://malaysia.indeed.com/viewjob?jk=c14e8aadcc4ebe0f): the posting asks, “Are you authorized to work in Malaysia without employer sponsorship?”
- [Scrum Master — ZOM-IN](https://malaysia.indeed.com/viewjob?jk=3118a6e9f4558e45): the posting says it is only open to local Malaysians.

The clean list is `malaysia_filtered_jobs.csv`; removed listings and their reasons are recorded in `malaysia_excluded_jobs.csv`. The filtered CSV includes a `matched_role` column. Eligibility checks only detect text visible in scraped listings. JobSpy cannot see questions that appear only inside an application form, so check the application page before proceeding.

## Priorities against your CV

### 1. Malaysia Product Manager / Senior Product Manager roles

This is the best first track for your current CV: 8+ years of product ownership, SEA-market experience, B2B platforms and marketplaces, analytics, monetization, and cross-functional engineering leadership.

- **[Senior Product Manager, Platform — Mudah.my](https://www.linkedin.com/jobs/view/4479406716)**: closest title/domain match to your marketplace and platform experience. The scraped result did not include the full job description.
- **[Product Manager — Involve Asia](https://my.jobstreet.com/job/95824843)**: potentially strong overlap with your AppsFlyer attribution, user acquisition, analytics, and revenue work. Verify the product scope in the full posting.
- **[Product Manager — Berwang Mobile Sdn Bhd](https://malaysia.indeed.com/viewjob?jk=70ffc87cb2958688)**: the description focuses on product strategy, revenue, subscriber growth, retention, and customer experience. Your growth and monetization work is relevant; telecom channels and agent commissions are not shown in your CV.
- **[Manager, Product Management (Vehicle Financing) — AEON Credit Service](https://my.jobstreet.com/job/96219065)**: automotive and insurance-integration experience is adjacent; direct lending or vehicle-finance experience is not stated.
- **[Senior Product Manager — NEXT Ventures](https://www.linkedin.com/jobs/view/4494996866)** and **[Senior Product Manager (B2B Product) — BTSE](https://www.linkedin.com/jobs/view/4481546051)**: promising from title and seniority, but the scraped results did not provide descriptions, so treat these as unverified.

### 2. Agile Project Manager / Scrum Master roles

Your CSPO, Agile/Scrum, Jira, and experience leading two sprint teams transfer well. Your CV does not explicitly say you held a dedicated Scrum Master role or facilitated every Scrum ceremony, so do not claim those unless you can support them with examples.

- **[Agile Project Manager / Scrum Master — Inter Island Group](https://malaysia.indeed.com/viewjob?jk=ea5e12c5dadc622e)**: relevant software-delivery, ceremony, stakeholder, risk, and blocker-removal duties; PSM/CSM is only an advantage. The position is permanent and on-site, with RM15,000 listed.
- **[Scrum Master — Erudite Innovation](https://malaysia.indeed.com/viewjob?jk=b7fee8bcc3e78ca1)**: technical team environment and Agile leadership are relevant; semiconductor experience is not shown in your CV.
- **[Business Analyst and Scrum Master — Soprano Design](https://www.linkedin.com/jobs/view/4489057597)** and **[Technical Business Analyst — Data Flows](https://my.jobstreet.com/job/96215944)**: potentially relevant hybrid roles, but full descriptions were not returned.

### 3. Business Analyst roles

Your Computer Science background, SQL, analytics, dashboards, and business/technical coordination are useful. The CV is lighter on formal requirements documentation, process modelling, and leading UAT. Most results were junior or graduate roles.

- **[IT Business Analyst — Cornerstone Infocomm](https://malaysia.indeed.com/viewjob?jk=38cb523cabcdda91)**: the duties include bridging business and IT, gap analysis, test planning, and UAT. Your technical/product background is relevant, but those specific BA/UAT activities should only be claimed if you have done them. It is a 12-month contract listed at RM6,000–8,000 per month.
- Business-data-analyst roles may use your SQL and dashboard experience, but check whether Python or other unlisted tools are mandatory.

### 4. Project Manager / Delivery Manager roles

Consider these selectively when the role is software or digital-product delivery. Your record of leading 10 engineers, coordinating eight apps, and reducing unexpected delays by 40% is useful. Many scraped results were in construction, logistics, data-centre infrastructure, retail, or IT service management; those are not strong matches based on the CV provided.

## Application prep

1. Lead with the Malaysia/Indonesia/Thailand experience and iCarSuite scale: 800+ dealers, RM125K first-month revenue, and a projected RM1.5M in year one.
2. Keep the measurable outcomes near the top: 40% fewer unexpected project delays after RICE rollout, My Garage contributing to up to 300K cars sold, 7,349 monthly chatbot leads, and Storyly's 10.7% engagement / 17.2% CTR increase.
3. For platform roles, emphasize APIs, integrations, product analytics, activation/retention funnels, and cross-functional delivery. For Agile roles, emphasize the two sprint teams, CSPO, Agile/Scrum, and Jira.
4. Before applying, confirm the listing is still open and review the full description. Do not claim direct lending, telecom, semiconductor, formal UAT, or dedicated Scrum Master experience unless you can substantiate it.

The filtered CSV is available at [malaysia_filtered_jobs.csv](malaysia_filtered_jobs.csv); the unfiltered board results remain in [malaysia_jobs.csv](malaysia_jobs.csv).
