# Change Impact Note – E-Learning Platform

**Prepared by:** Jayasree R  
**Record type:** Sprint simulation

Day 6: Product Owner requests certificate download (LRN-310, 5 SP) for launch. Remove unstarted LRN-308 discussion feature (5 SP), subject to Developer feasibility assessment. Revised scope = 30 - 5 + 5 = 30 SP. Rating remains in scope as shown in the sample board. Other lower-priority features wait. Core goal remains unchanged.
Certificate acceptance: only eligible course completers can download a PDF with correct name, course and date; unauthorised requests rejected.
| Key | SP | Day 6 sample status |
|---|---:|---|
| LRN-310 | 5 | To Do |
| LRN-307 | 2 | To Do |
| LRN-302 | 8 | In Progress |
| LRN-304 | 5 | In Progress / Blocked |
| LRN-303 | 5 | In Review |
| LRN-301 | 5 | Done |
![Supplied simulated Jira board](JiraBoard.png)
## Blocked developer stand-up
Yesterday: implemented progress dashboard UI. Today: clarify progress API fields and prepare mock tests. Impediment: missing API contract blocks integration (LRN-304).
Scrum Master flags the story, arranges backend/frontend discussion on Day 6, assigns contract clarification to backend owner by Day 7 and escalates if unresolved. PO and Developers protect goal-critical work; defer certificate if feasibility changes.
## Automation and DoD
Unit tests validate scoring, progress and certificate eligibility. Linting checks coding standards. CI runs build and tests on pull requests; review and merge require passing checks. Automation supports DoD but does not replace acceptance and integration testing.
