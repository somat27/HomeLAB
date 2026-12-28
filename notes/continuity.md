# Continuity checks

## DNS

**Observed.** When I selected each resolver manually over IPv4 and IPv6, each resolved an allowed name and blocked a test domain. That leaves automatic failover unverified.

**Proposed test.** On a disposable client with automatic DNS settings, use a local test zone and a fresh name for every lookup. Check normal operation, then make each resolver unreachable in turn. Repeat over IPv4 and IPv6.

**Pass criteria.** Every lookup must return the expected answer before the application times out, without manual intervention. Record elapsed time and confirm which resolver answered in the query logs.

## UPS

**Documented.** The operating notes describe Network UPS Tools monitoring and a shutdown routine. Battery runtime, physical connections and shutdown under load remain unverified.

**Proposed test.** Replay power events in an isolated environment. Replace the shutdown command with a recorder.

**Pass criteria.** If power returns before the shutdown delay expires, the recorder must stay empty beyond the deadline. Repeated low-battery alerts during a single outage must produce exactly one shutdown request.
