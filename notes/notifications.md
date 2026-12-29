## Consumer lag
When notifications arrive late, compare the Kafka consumer group's committed offsets with each partition's log end offset. Growing lag on just one partition can indicate an uneven key distribution. Check processing duration and downstream latency before increasing the consumer count.

## Duplicate delivery
A worker may send an email, then crash before committing its offset. Reprocessing the event can send the same email twice. Pass a stable notification ID as the provider's idempotency key when supported. Keep a delivery record for reconciliation and test the crash window.

## Provider throttling
An HTTP 429 response from the email provider signals a rate limit. Respect Retry-After where available, cap retries and introduce jitter. Track throttled requests separately from permanent failures so a retry burst does not overload the provider.

## Invalid payload
A deserialization error on one Kafka record can block a partition. Inspect the event version, required fields and JSON types. Route malformed messages to a dead letter topic with their original partition and offset so they can be reviewed before replay.

## Redis outage
If the rate limiter cannot connect to Redis, check the service hostname and port from the worker container. For this demo, pause outbound sends while the shared quota is unavailable. Record how many jobs are waiting before resuming dispatch.
