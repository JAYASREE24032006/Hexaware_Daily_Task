# Sprint Plan – Airline Web Check-in

**Prepared by:** Jayasree R  
**Record type:** Sprint simulation

## 1. Capacity
Six members × 8 days × 8 hours = 384 hours. Effective capacity = 384 × 0.70 = 268.8 hours (33.6 person-days). Assuming 8 hours/day and a provisional 10 focused hours/SP planning rate, approximately 26.88 SP is available. Select 24 SP from the sample board; the rate is not a universal conversion.
## 2. Sprint goal and readiness
Deliver tested PNR lookup, seat selection and check-in window validation, including paid upgrades if gateway validation succeeds.
| Key | Story | SP | DoR dependency checked at planning |
|---|---|---:|---|
| AIR-201 | PNR web check-in | 5 | Booking test data |
| AIR-202 | Interactive seat map | 8 | Seat inventory API |
| AIR-203 | Seat upgrade payment | 8 | Sandbox initially available |
| AIR-207 | Check-in window validation | 3 | Flight timing rules |
| Total | | 24 | |
All stories have clear scope, acceptance criteria, estimates and identified dependencies. The sandbox outage occurs after planning.
## 3. Acceptance criteria
| Story | Expected outcome | Negative check |
|---|---|---|
| AIR-201 | Valid PNR retrieves booking | Invalid PNR rejected |
| AIR-202 | Available seat saved | Occupied seat rejected |
| AIR-203 | Successful payment confirms upgrade | Failed or duplicate payment cannot confirm twice |
| AIR-207 | Eligible time permits check-in | Outside window rejected |
![Supplied simulated Jira board](JiraBoard.png)
## 4. Next sprint refinement
| Key | Story | Initial SP | Refined SP |
|---|---|---:|---:|
| AIR-208 | Flight change management | 13 | Split |
| AIR-209 | Baggage allowance | 5 | 5 |
| AIR-210 | Confirmation email | 3 | 3 |
| AIR-211 | Contact update | 3 | 3 |
| AIR-212 | Mobile check-in | 8 | 8 |
Split AIR-208 into search eligible flights (5 SP), validate change rules (3 SP), and confirm updated booking (5 SP). Total remains 13 SP. Each slice has its own testable result. PO orders the backlog and Developers estimate.
