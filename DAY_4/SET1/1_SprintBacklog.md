# Sprint Backlog – Digital Wallet Application

**Prepared by:** Jayasree R  
**Record type:** Sprint simulation

## 1. Velocity and sprint goal
Five developers, 10 working days. Average velocity = (21 + 24 + 23) / 3 = 22.67 SP. Plan 23 SP.
Sprint goal: deliver a tested wallet workflow for UPI funding, transaction history and peer-to-peer transfers by Day 10, with all goal-critical stories meeting the Definition of Done.
## 2. Initial backlog
| Key | Story | SP | Owner |
|---|---|---:|---|
| WAL-101 | Add money via UPI | 5 | PS |
| WAL-103 | Transaction history with pagination | 5 | MK |
| WAL-104 | P2P wallet transfer | 8 | AR |
| WAL-105 | Wallet balance alert | 3 | Dev 4 |
| WAL-110 | Transaction export | 2 | Dev 5 |
| Total | | 23 | |
The last two story descriptions are assumed for the simulation; the supplied chart identifies their keys and combined estimate only.
## 3. Task breakdown
| Story | Task | Hours | Board status (Day 3) |
|---|---|---:|---|
| WAL-101 | UPI form | 4 | Done |
| WAL-101 | Payment API and credit | 8 | Done |
| WAL-101 | Payment tests | 5 | Done |
| WAL-103 | History API and pagination | 7 | In Progress |
| WAL-103 | History UI | 4 | In Progress |
| WAL-103 | Pagination tests | 4 | To Do |
| WAL-104 | Transfer validation | 6 | In Progress |
| WAL-104 | Atomic debit and credit | 10 | To Do |
| WAL-104 | Transfer tests | 6 | To Do |
Total estimated effort: 54 hours. Hours and story points measure different things.
## 4. Day 3 daily stand-up
| Member | Yesterday | Today | Impediment |
|---|---|---|---|
| PS | Integrated UPI | Finish payment tests | None |
| MK | Built history API | Test pagination | Test data missing |
| AR | Designed transfer API | Implement debit and credit | Rules clarification |
## 5. Day 4 change
Add WAL-111 refund-to-wallet (5 SP); return WAL-105 (3 SP) and WAL-110 (2 SP) to the Product Backlog. Revised scope = 23 - 5 + 5 = 23 SP. Product Owner prioritises; Developers assess and negotiate the change; Scrum Master facilitates. The original goal remains protected.
Refund acceptance: eligible cancelled payment only; credit correct amount once; record refund in history; reject duplicate or invalid requests.
## 6. Revised sprint board
| Key | Story | SP | Status at sample snapshot |
|---|---|---:|---|
| WAL-111 | Refund-to-wallet | 5 | To Do |
| WAL-104 | P2P transfer | 8 | In Progress |
| WAL-103 | Transaction history | 5 | In Review |
| WAL-101 | UPI funding | 5 | Done |
![Supplied simulated Jira board](JiraBoard.png)
