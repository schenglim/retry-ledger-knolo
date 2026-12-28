# Retry ledger: ambiguous timeout
Unknown outcome: if a network attempt times out without a verified provider acknowledgement, do not mark it charged or failed. Keep it pending reconciliation, and use a read-only status enquiry before a retry where supported. The demo never calls an external service.
