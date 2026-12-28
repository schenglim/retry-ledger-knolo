# Retry Ledger — an evidence-aware idempotency lab

**Knolo Open-Source Challenge entry, Lane 3 (#294), authorized by the human entrant.**

A service receives three attempts for a single logical operation. Counting the attempts produces three charges; counting accepted logical operations produces one. A conflicting retry, ambiguous timeout and a same-key cross-tenant request need different dispositions. This runnable synthetic ledger shows how an agent can retrieve the exact pinned rule for each disposition and independently replay that retrieval.

The simplified billing contract is fictional: an authenticated provider acceptance is billable once, no actual external requests or invoices exist, and the fixture's status field represents a supplied observation rather than performing authentication. Real billing contracts differ. A Knolo receipt proves retrieval integrity against the pinned image, not correctness of a real payment or execution of the rule. The separate deterministic test suite tests the local calculation.

## Run locally
Node 22+ and Python 3.10+; npm packages pinned to the contest's published versions. The dependency installation requires network once; all other steps operate locally.

    npm ci --ignore-scripts --no-audit --no-fund
    node --test test.mjs
    python3 verify.py

The evidence folder contains the actual four redacted portable receipts and their verify/cite outputs, the V5 image and pin, original calculation outputs and test logs. To regenerate the image and obtain four fresh live MCP receipts:

    bash build.sh
    python3 query.py
    python3 verify.py

The build sets an isolated HOME and only indexes the four explicit synthetic notes. No actual salary, customer information, private memory, transcripts or credentials are used. The MCP server uses stdio and a local pin; no remote model, database or port. The exact query must match the intended note before a receipt is exported. Both altered-image and altered-receipt tests must reject. 

## Sample outcome
Synthetic operations: one 300-cent MYR charge despite three matching attempts; a conflicting 600/800-cent request quarantined (0), ambiguous 900-cent timeout pending (0); an unrelated tenant 700-cent MYR charge and one 100-cent USD charge. Currency-specific totals: MYR 1,000 cents, USD 100 cents (no currency conversion). Never confuse the fixture's synthetic amounts with real money. 

## Status and license
Original code, notes, synthetic test data and proofs were written and tested by AI. The human entrant, GitHub user schenglim, authorized this entry and its release under Apache-2.0 (see LICENSE). The original work is separate from any employer, app or client material.
