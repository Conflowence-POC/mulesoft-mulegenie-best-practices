# Semiconductor manufacturing: coexistence and modernization lab
**Status: design only; not an executed migration or EMS-equivalence test.**

Use synthetic work order, lot status and inventory events; a JMS broker such as ActiveMQ Artemis can simulate generic messaging, not TIBCO-specific behavior. Use licensed Mule runtime/connectors as required.
1. Send synthetic lot status events to a legacy-side queue; record delivery assumptions.
2. Build a Mule consumer to validate, map and persist events into a test store with durable idempotency.
3. Expose read-only lot status API; test contract, authentication failures and tenant boundary.
4. Run duplicate, malformed, delayed and unavailable-store cases; reconcile exact counts and business effects.
5. Introduce new-event publisher in parallel; verify ordering requirements and controlled retries.
6. Demonstrate rollback by stopping the new consumer and restoring approved routing without loss.
Capture diagrams, broker config, runtime/license matrix, source fixtures, MUnit/integration test logs, and reconciliation report. Never claim EMS parity from a surrogate.
