# Scrum Documentation – Online Grocery Delivery Application

**Prepared by:** Jayasree R

**Proposed project key:** GRO | **3 epics, 12 stories, 41 SP**

## 1. Product vision

Help supermarket customers order fresh groceries online with reliable stock information, secure payment and convenient home delivery.

## 2. Scrum roles

| Role | Responsibility | Anti-pattern |
|---|---|---|
| Product Owner | Order backlog by customer value | Change priorities without explanation |
| Scrum Master | Facilitate Scrum and remove blockers | Allocate tasks as a manager |
| Developers | Build and test a usable increment | Leave testing until the end |

## 3. Epics and INVEST review

Browse and Search, Cart and Checkout, Delivery Tracking. See the accompanying CSV files.

INVEST: Independent, Negotiable, Valuable, Estimable, Small, Testable. The following is a proposed refinement assessment, not a completed team review.

| Story | I | N | V | E | S | T | Testable outcome |
|---|---|---|---|---|---|---|---|
| GRO-101 | Yes | Yes | Yes | Yes | Yes | Yes | Browse grocery aisles can be demonstrated with valid test data |
| GRO-102 | Yes | Yes | Yes | Yes | Yes | Yes | Search by item name can be demonstrated with valid test data |
| GRO-103 | Yes | Yes | Yes | Yes | Yes | Yes | Filter available stock can be demonstrated with valid test data |
| GRO-104 | Yes | Yes | Yes | Yes | Yes | Yes | Inspect pack details can be demonstrated with valid test data |
| GRO-105 | Yes | Yes | Yes | Yes | Yes | Yes | Add grocery to basket can be demonstrated with valid test data |
| GRO-106 | Yes | Yes | Yes | Yes | Yes | Yes | Edit basket quantity can be demonstrated with valid test data |
| GRO-107 | Yes | Yes | Yes | Yes | Yes | Yes | Choose delivery window can be demonstrated with valid test data |
| GRO-108 | Yes | Yes | Yes | Yes | Yes | Yes | Pay for groceries can be demonstrated with valid test data |
| GRO-109 | Yes | Yes | Yes | Yes | Yes | Yes | Check order progress can be demonstrated with valid test data |
| GRO-110 | Yes | Yes | Yes | Yes | Yes | Yes | View arrival estimate can be demonstrated with valid test data |
| GRO-111 | Yes | Yes | Yes | Yes | Yes | Yes | Get dispatch alert can be demonstrated with valid test data |
| GRO-112 | Yes | Yes | Yes | Yes | Yes | Yes | Review delivery history can be demonstrated with valid test data |

**Rewrite:** Original combined search by item name and filter available stock in one story. This fails Small and Estimable and makes independent testing harder. Split into two user-visible outcomes:

- GRO-102: As a shopper, I want to search by grocery name so that I can locate a specific item.
- GRO-103: As a shopper, I want to filter out unavailable groceries so that I can avoid unavailable items.

**Rewrite:** Original combined check order progress and get dispatch alert in one story. This fails Small and Estimable and makes independent testing harder. Split into two user-visible outcomes:

- GRO-109: As a shopper, I want to view current order status so that I can know when groceries will arrive.
- GRO-111: As a shopper, I want to receive an out-for-delivery alert so that I can prepare for arrival.

## 4. Acceptance criteria

### GRO-102 – Search by item name
Given the catalog contains rice.  
When the shopper searches rice.  
Then matching items appear.

### GRO-105 – Add grocery to basket
Given an item is available.  
When the shopper adds it.  
Then the basket shows the item and price.

### GRO-107 – Choose delivery window
Given an open window exists.  
When the shopper selects it.  
Then the window is reserved for checkout.

### GRO-108 – Pay for groceries
Given checkout details are valid.  
When payment succeeds.  
Then an order reference appears.

### GRO-109 – Check order progress
Given the shopper owns an order.  
When the order is opened.  
Then its latest status appears.

### GRO-105 – Add grocery to basket
Given an item is out of stock.  
When the shopper adds it.  
Then the request is rejected with a stock message.

## 5. Prioritisation and Planning Poker

MoSCoW: Must Have = essential; Should Have = important; Could Have = optional; Won’t Have = deferred. Subscriptions are deferred.

Fibonacci scale: 1, 2, 3, 5, 8, 13. Votes below are illustrative, not actual team votes.

| Story | Example votes | Final SP |
|---|---|---:|
| GRO-101 | 3, 3, 3, 5 | 3 |
| GRO-102 | 3, 3, 3, 5 | 3 |
| GRO-103 | 3, 3, 3, 5 | 3 |
| GRO-104 | 2, 2, 2, 3 | 2 |
| GRO-105 | 3, 3, 3, 5 | 3 |
| GRO-106 | 3, 3, 3, 5 | 3 |
| GRO-107 | 5, 5, 5, 8 | 5 |
| GRO-108 | 8, 8, 8, 13 | 8 |
| GRO-109 | 3, 3, 3, 5 | 3 |
| GRO-110 | 3, 3, 3, 5 | 3 |
| GRO-111 | 3, 3, 3, 5 | 3 |
| GRO-112 | 2, 2, 2, 3 | 2 |

**Reference story:** GRO-102 – Search by item name (3 SP), selected for clear inputs and observable output. Higher estimates reflect validation, integration or concurrency risks.

**Total backlog:** 41 SP.

## 6. Jira publication
Create the epics and link stories using the actual Jira parent keys. Map summary, user story, priority, labels and story points. Add acceptance criteria to descriptions. Configure To Do, In Progress, In Review and Done. Attach the DoR/DoD and capture the actual board after import.
