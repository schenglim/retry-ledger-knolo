# Retry ledger: conflicting operation content
Payload conflict: a repeated tenant and operation key with a different amount, currency or destination is not an ordinary retry. Quarantine the entire operation for review; exclude it from the reconciled charge subtotal. Use a fresh operation key only after an authorized new request.
