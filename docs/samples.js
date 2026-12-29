const notes = [
  {
    "id": "notifications/consumer-lag",
    "title": "Consumer lag",
    "body": "When notifications arrive late, compare the Kafka consumer group's committed offsets with each partition's log end offset. Growing lag on just one partition can indicate an uneven key distribution. Check processing duration and downstream latency before increasing the consumer count."
  },
  {
    "id": "notifications/duplicate-delivery",
    "title": "Duplicate delivery",
    "body": "A worker may send an email, then crash before committing its offset. Reprocessing the event can send the same email twice. Pass a stable notification ID as the provider's idempotency key when supported. Keep a delivery record for reconciliation and test the crash window."
  },
  {
    "id": "notifications/provider-throttling",
    "title": "Provider throttling",
    "body": "An HTTP 429 response from the email provider signals a rate limit. Respect Retry-After where available, cap retries and introduce jitter. Track throttled requests separately from permanent failures so a retry burst does not overload the provider."
  },
  {
    "id": "notifications/invalid-payload",
    "title": "Invalid payload",
    "body": "A deserialization error on one Kafka record can block a partition. Inspect the event version, required fields and JSON types. Route malformed messages to a dead letter topic with their original partition and offset so they can be reviewed before replay."
  },
  {
    "id": "notifications/redis-outage",
    "title": "Redis outage",
    "body": "If the rate limiter cannot connect to Redis, check the service hostname and port from the worker container. For this demo, pause outbound sends while the shared quota is unavailable. Record how many jobs are waiting before resuming dispatch."
  },
  {
    "id": "services/port-conflict",
    "title": "Port conflict",
    "body": "When Docker reports that a host port is already allocated, inspect running containers and local services to identify the listener. Choose a free host port for the web service and update its local URL. Keep the internal container port unchanged."
  },
  {
    "id": "services/cors-preflight",
    "title": "CORS preflight",
    "body": "A browser can send an OPTIONS request before a cross-origin POST. If preflight returns 405 while Postman works, inspect allowed methods, headers and the exact frontend origin in the API's CORS middleware. Retest in a browser."
  },
  {
    "id": "services/database-startup",
    "title": "Database startup",
    "body": "A Hibernate dialect error at startup can follow a failed JDBC connection. Inspect the earliest database exception in the logs. Verify the PostgreSQL host, port, database name and driver from the application container before changing dialect settings."
  },
  {
    "id": "services/missing-session",
    "title": "Missing session",
    "body": "If the dashboard redirects to login immediately after authentication, inspect the session cookie's domain, path and expiry in the browser. Verify the client sends the cookie on the next request and that the server can resolve its session ID."
  },
  {
    "id": "services/verification-email",
    "title": "Verification email",
    "body": "In the demo environment, account confirmation messages go to Mailpit. If a verification email is missing, check the local inbox and SMTP host configured for the backend. Verify that the signup flow queued a message before investigating the mail service."
  },
  {
    "id": "video/wrong-player",
    "title": "Wrong player",
    "body": "If the detector tracks the wicketkeeper instead of the batter, inspect bounding boxes near the crease across consecutive frames. Compare each candidate with the selected batting region and check whether the tracked identity switches during the shot."
  },
  {
    "id": "video/missing-elbow",
    "title": "Missing elbow",
    "body": "When MediaPipe loses the elbow or wrist landmark, review the frame for occlusion or cropping. Try a side-view clip with the full body visible. Exclude frames with low landmark visibility from joint angle calculations."
  }
];
const stopWords = ["a", "about", "after", "an", "and", "are", "as", "at", "be", "before", "but", "can", "do", "does", "explain", "for", "from", "getting", "has", "have", "help", "how", "i", "if", "in", "is", "it", "me", "my", "of", "on", "or", "please", "should", "still", "tell", "that", "the", "this", "to", "us", "was", "what", "when", "where", "which", "why", "will", "with", "would", "you"];
