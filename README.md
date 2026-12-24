# SiteChain V2.0 — Construction Operations & Evidence-Gated ERP

> **No step moves forward without its required proof.**

SiteChain V2.0 is a role-based construction operations, procurement, scope-governance, and evidence-gated billing workspace. Every workflow enforces strict proof before state transitions—from daily site reporting and material delivery verification to immutable scope versioning and milestone billing.

---

## Key Capabilities

- **Role-Specific Dashboards & Navigation**
  - **ADMIN** (`Arun Kumar`): Executive portfolio command, approval limits, tenant isolation, and governance.
  - **MANAGER** (`Priya Nair`): Project control, daily update acceptance, scope change approvals, work acceptance, and blocker resolution.
  - **SUPERVISOR** (`Karthik S`): Field progress reporting, crew tracking, and bilingual **SiteChain AI** (Tamil / English).
  - **PROCUREMENT** (`Divya R`): Strict spec + unit-matched quotation comparison, purchase orders, and partial/full delivery verification.
  - **ACCOUNTS** (`Suresh M`): Evidence-gated billing, partial payment receipts, and outstanding balance tracking.
- **Core Workflows**
  - **W1 — Daily Site Updates**: Separate tracking of `reportedPct` vs. `acceptedPct`.
  - **W2 — Procurement & Delivery Verification**: Rejects non-comparable quotes (unit/spec mismatch) and flags over-deliveries.
  - **W3 — Scope Change & Immutable Versioning**: Preserves historical scope versions (`v1`, `v2`, …) and flags affected activities/milestones for mandatory re-review.
  - **W4 — Evidence-Gated Billing & Handover**: Blocks bill approval until 100% work acceptance is recorded; tracks defect snag lists.
  - **Why-Blocked Engine**: Real-time root-cause chain identifying exact blocking entities and responsible roles.
  - **SiteChain AI**: Offline-safe Tamil/English structured daily report parser that never fabricates missing fields.

---

## Project Structure

```text
.
├── frontend/               # React + Tailwind CSS + Lucide Icons workspace
│   ├── public/             # Static assets & HTML entry
│   ├── src/
│   │   ├── App.js          # Main SiteChain V2.0 application
│   │   └── index.css       # Tailwind CSS entry
│   └── package.json
├── backend/                # Backend workspace
└── README.md
```

---

## Getting Started

### Prerequisites

- Node.js 18+ and npm

### Run Locally

```bash
cd frontend
npm install
npm start
```

### Production Build

```bash
cd frontend
npm run build
```
