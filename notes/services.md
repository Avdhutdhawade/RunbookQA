## Port conflict
When Docker reports that a host port is already allocated, inspect running containers and local services to identify the listener. Choose a free host port for the web service and update its local URL. Keep the internal container port unchanged.

## CORS preflight
A browser can send an OPTIONS request before a cross-origin POST. If preflight returns 405 while Postman works, inspect allowed methods, headers and the exact frontend origin in the API's CORS middleware. Retest in a browser.

## Database startup
A Hibernate dialect error at startup can follow a failed JDBC connection. Inspect the earliest database exception in the logs. Verify the PostgreSQL host, port, database name and driver from the application container before changing dialect settings.

## Missing session
If the dashboard redirects to login immediately after authentication, inspect the session cookie's domain, path and expiry in the browser. Verify the client sends the cookie on the next request and that the server can resolve its session ID.

## Verification email
In the demo environment, account confirmation messages go to Mailpit. If a verification email is missing, check the local inbox and SMTP host configured for the backend. Verify that the signup flow queued a message before investigating the mail service.
