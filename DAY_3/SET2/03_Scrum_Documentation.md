# Scrum Documentation – Insurance Claims Portal

**Prepared by:** Jayasree R

**Proposed project key:** ICP | **4 epics, 12 stories, 45 SP**

## 1. Product vision

Help insured customers register claims, provide evidence and follow settlement decisions without repeated office visits.

## 2. Scrum roles

| Role | Responsibility | Anti-pattern |
|---|---|---|
| Product Owner | Order backlog by customer value | Change priorities without explanation |
| Scrum Master | Facilitate Scrum and remove blockers | Allocate tasks as a manager |
| Developers | Build and test a usable increment | Leave testing until the end |

### Waterfall versus Agile
Waterfall fixes requirements before sequential design, development and testing. Agile delivers small usable increments and incorporates feedback each sprint. Agile suits claims because document rules and customer needs can change; early registration and tracking increments can be reviewed before settlement features are added.

### Events and artifacts
Sprint Planning selects work and sets a Sprint Goal; Daily Scrum inspects progress; Sprint Review gathers stakeholder feedback; Retrospective improves teamwork. The Sprint contains these events. Product Backlog holds ordered work (Product Goal); Sprint Backlog holds the selected work and plan (Sprint Goal); Increment is usable work meeting the Definition of Done.

## 3. Epics and INVEST review

Claim Registration, Document Upload, Claim Tracking, Settlement Notifications. See the accompanying CSV files.

INVEST: Independent, Negotiable, Valuable, Estimable, Small, Testable. The following is a proposed refinement assessment, not a completed team review.

| Story | I | N | V | E | S | T | Testable outcome |
|---|---|---|---|---|---|---|---|
| ICP-101 | Yes | Yes | Yes | Yes | Yes | Yes | Enter claim details can be demonstrated with valid test data |
| ICP-102 | Yes | Yes | Yes | Yes | Yes | Yes | Submit claim can be demonstrated with valid test data |
| ICP-103 | Yes | Yes | Yes | Yes | Yes | Yes | View claim receipt can be demonstrated with valid test data |
| ICP-104 | Yes | Yes | Yes | Yes | Yes | Yes | Upload claim evidence can be demonstrated with valid test data |
| ICP-105 | Yes | Yes | Yes | Yes | Yes | Yes | Replace rejected document can be demonstrated with valid test data |
| ICP-106 | Yes | Yes | Yes | Yes | Yes | Yes | View document checklist can be demonstrated with valid test data |
| ICP-107 | Yes | Yes | Yes | Yes | Yes | Yes | Check claim status can be demonstrated with valid test data |
| ICP-108 | Yes | Yes | Yes | Yes | Yes | Yes | View claim timeline can be demonstrated with valid test data |
| ICP-109 | Yes | Yes | Yes | Yes | Yes | Yes | Read information request can be demonstrated with valid test data |
| ICP-110 | Yes | Yes | Yes | Yes | Yes | Yes | Receive settlement alert can be demonstrated with valid test data |
| ICP-111 | Yes | Yes | Yes | Yes | Yes | Yes | View settlement amount can be demonstrated with valid test data |
| ICP-112 | Yes | Yes | Yes | Yes | Yes | Yes | Receive payment update can be demonstrated with valid test data |

**Rewrite:** Original combined enter claim details and submit claim in one story. This fails Small and Estimable and makes independent testing harder. Split into two user-visible outcomes:

- ICP-101: As a policyholder, I want to enter policy number and incident details so that I can start a claim.
- ICP-102: As a policyholder, I want to submit validated claim details so that I can obtain a claim reference.

**Rewrite:** Original combined upload claim evidence and replace rejected document in one story. This fails Small and Estimable and makes independent testing harder. Split into two user-visible outcomes:

- ICP-104: As a policyholder, I want to upload a PDF or image so that I can support my claim.
- ICP-105: As a policyholder, I want to replace a rejected file so that I can correct my evidence.

## 4. Acceptance criteria

### ICP-101 – Enter claim details
Given a valid policy exists.  
When the customer enters valid incident details.  
Then the details pass validation.

### ICP-102 – Submit claim
Given all required details are valid.  
When the customer submits.  
Then a unique claim reference is created.

### ICP-103 – View claim receipt
Given a claim was submitted.  
When the customer opens its receipt.  
Then the reference and submission date appear.

### ICP-102 – Submit claim
Given the policy number is missing.  
When the customer submits.  
Then no claim is created and a validation message appears.

## 5. Prioritisation and Planning Poker

MoSCoW: Must Have = essential; Should Have = important; Could Have = optional; Won’t Have = deferred. Automated fraud scoring is deferred.

Fibonacci scale: 1, 2, 3, 5, 8, 13. Votes below are illustrative, not actual team votes.

| Story | Example votes | Final SP |
|---|---|---:|
| ICP-101 | 5, 5, 5, 8 | 5 |
| ICP-102 | 5, 5, 5, 8 | 5 |
| ICP-103 | 2, 2, 2, 3 | 2 |
| ICP-104 | 5, 5, 5, 8 | 5 |
| ICP-105 | 3, 3, 3, 5 | 3 |
| ICP-106 | 3, 3, 3, 5 | 3 |
| ICP-107 | 3, 3, 3, 5 | 3 |
| ICP-108 | 3, 3, 3, 5 | 3 |
| ICP-109 | 3, 3, 3, 5 | 3 |
| ICP-110 | 5, 5, 5, 8 | 5 |
| ICP-111 | 3, 3, 3, 5 | 3 |
| ICP-112 | 5, 5, 5, 8 | 5 |

**Reference story:** ICP-102 – Submit claim (5 SP), selected for clear inputs and observable output. Higher estimates reflect validation, integration or concurrency risks.

**Total backlog:** 45 SP.

**Outlier discussion:** For evidence upload, an 8-point vote reflects file security and storage risks. Assuming an existing storage service and agreed file limits, the illustrative consensus is 5 points; revisit if those assumptions fail.

## 6. Jira publication
Create the epics and link stories using the actual Jira parent keys. Map summary, user story, priority, labels and story points. Add acceptance criteria to descriptions. Configure To Do, In Progress, In Review and Done. Attach the DoR/DoD and capture the actual board after import.
