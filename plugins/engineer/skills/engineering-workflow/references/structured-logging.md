# Structured logging

1. Start with an incident question, such as which export attempt failed after a retry. Inspect the events and context the existing logger already supplies.
2. Define the smallest queryable event for each relevant outcome. Reuse the project's timestamp, severity, service, event name, and correlation fields. Distinguish a retry from a terminal failure.
3. Trace the correlation ID through the request, queue, and worker. Carry the operation ID across retries and record each attempt separately. Clear request context before the worker takes another job.
4. Allow only fields needed for the query. Keep credentials, raw payloads, and sensitive personal data out of events, including exception details.
5. Verify the proposed query against a disposable success and a retried failure when execution is in scope. Confirm it reconstructs each operation without mixing concurrent requests or exposing sensitive values. Otherwise return the event examples and the check still needed.
