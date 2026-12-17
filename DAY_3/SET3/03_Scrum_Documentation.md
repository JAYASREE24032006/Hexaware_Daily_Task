# Scrum Documentation – Hospital Appointment Booking Application

**Prepared by:** Jayasree R

**Proposed project key:** HAB | **4 epics, 12 stories, 40 SP**

## 1. Product vision

Help patients arrange consultations conveniently while hospital staff maintain accurate doctor availability.

## 2. Scrum roles

| Role | Responsibility | Anti-pattern |
|---|---|---|
| Product Owner | Order backlog by customer value | Change priorities without explanation |
| Scrum Master | Facilitate Scrum and remove blockers | Allocate tasks as a manager |
| Developers | Build and test a usable increment | Leave testing until the end |

### Stakeholder mapping
| Stakeholder | Role |
|---|---|
| Hospital service lead | Product Owner |
| Agile facilitator | Scrum Master |
| Engineers and testers | Developers |
| Patients | Customer |
| Doctors and scheduling staff | Customer / operational stakeholder |
| Hospital management | Customer / sponsor |

## 3. Epics and INVEST review

Appointment Booking, Rescheduling and Cancellation, Appointment Reminders, Doctor Schedule Management. See the accompanying CSV files.

INVEST: Independent, Negotiable, Valuable, Estimable, Small, Testable. The following is a proposed refinement assessment, not a completed team review.

| Story | I | N | V | E | S | T | Testable outcome |
|---|---|---|---|---|---|---|---|
| HAB-101 | Yes | Yes | Yes | Yes | Yes | Yes | Find doctors by department can be demonstrated with valid test data |
| HAB-102 | Yes | Yes | Yes | Yes | Yes | Yes | View consultation slots can be demonstrated with valid test data |
| HAB-103 | Yes | Yes | Yes | Yes | Yes | Yes | Confirm appointment can be demonstrated with valid test data |
| HAB-104 | Yes | Yes | Yes | Yes | Yes | Yes | Change appointment time can be demonstrated with valid test data |
| HAB-105 | Yes | Yes | Yes | Yes | Yes | Yes | Cancel future appointment can be demonstrated with valid test data |
| HAB-106 | Yes | Yes | Yes | Yes | Yes | Yes | View appointment history can be demonstrated with valid test data |
| HAB-107 | Yes | Yes | Yes | Yes | Yes | Yes | Receive booking alert can be demonstrated with valid test data |
| HAB-108 | Yes | Yes | Yes | Yes | Yes | Yes | Get visit reminder can be demonstrated with valid test data |
| HAB-109 | Yes | Yes | Yes | Yes | Yes | Yes | Set reminder preference can be demonstrated with valid test data |
| HAB-110 | Yes | Yes | Yes | Yes | Yes | Yes | Publish consultation slots can be demonstrated with valid test data |
| HAB-111 | Yes | Yes | Yes | Yes | Yes | Yes | Block unavailable slot can be demonstrated with valid test data |
| HAB-112 | Yes | Yes | Yes | Yes | Yes | Yes | View daily consultations can be demonstrated with valid test data |

**Rewrite:** Original combined confirm appointment and get visit reminder in one story. This fails Small and Estimable and makes independent testing harder. Split into two user-visible outcomes:

- HAB-103: As a patient, I want to reserve an open slot so that I can secure a consultation.
- HAB-108: As a patient, I want to receive a reminder 24 hours before a visit so that I can avoid missing it.

**Rewrite:** Original combined cancel future appointment and view appointment history in one story. This fails Small and Estimable and makes independent testing harder. Split into two user-visible outcomes:

- HAB-105: As a patient, I want to cancel my confirmed future booking so that I can release the slot.
- HAB-106: As a patient, I want to view previous appointment changes so that I can verify my bookings.

**Testability rewrite:** Replace “cancel easily” with cancellation of a confirmed future booking; verify Cancelled status and release of the slot.

## 4. Acceptance criteria

### HAB-103 – Confirm appointment
Given a signed-in patient selects an open slot.  
When the patient confirms.  
Then a unique appointment is created and the slot is reserved.

### HAB-103 – Confirm appointment
Given another patient already reserved the slot.  
When the patient confirms it.  
Then the request is rejected without duplicate booking.

### HAB-105 – Cancel future appointment
Given a patient owns a confirmed future booking.  
When the patient cancels.  
Then the status becomes Cancelled and the slot is released.

### HAB-105 – Cancel future appointment
Given the booking belongs to another patient.  
When cancellation is requested.  
Then access is denied and the booking is unchanged.

## 5. Prioritisation and Planning Poker

MoSCoW: Must Have = essential; Should Have = important; Could Have = optional; Won’t Have = deferred. Video consultations are deferred.

Fibonacci scale: 1, 2, 3, 5, 8, 13. Votes below are illustrative, not actual team votes.

| Story | Example votes | Final SP |
|---|---|---:|
| HAB-101 | 3, 3, 3, 5 | 3 |
| HAB-102 | 3, 3, 3, 5 | 3 |
| HAB-103 | 5, 5, 5, 8 | 5 |
| HAB-104 | 5, 5, 5, 8 | 5 |
| HAB-105 | 3, 3, 3, 5 | 3 |
| HAB-106 | 2, 2, 2, 3 | 2 |
| HAB-107 | 3, 3, 3, 5 | 3 |
| HAB-108 | 3, 3, 3, 5 | 3 |
| HAB-109 | 2, 2, 2, 3 | 2 |
| HAB-110 | 5, 5, 5, 8 | 5 |
| HAB-111 | 3, 3, 3, 5 | 3 |
| HAB-112 | 3, 3, 3, 5 | 3 |

**Reference story:** HAB-102 – View consultation slots (3 SP), selected for clear inputs and observable output. Higher estimates reflect validation, integration or concurrency risks.

**Total backlog:** 40 SP.

Business value is scored 1–5; effort is Fibonacci SP. Rank by value first, then value/effort, as in the CSV. Story points measure relative complexity, effort and uncertainty; hours measure time, with no fixed conversion.

## 6. Jira publication
Create the epics and link stories using the actual Jira parent keys. Map summary, user story, priority, labels and story points. Add acceptance criteria to descriptions. Configure To Do, In Progress, In Review and Done. Attach the DoR/DoD and capture the actual board after import.
