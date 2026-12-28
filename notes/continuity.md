# Testing continuity at the client

## DNS

I have used two Pi-hole resolvers on separate machines with replicated configuration. Each keeps its own query history. The goal is for clients to retain name resolution when one resolver becomes unavailable.

A direct query to each resolver checks that both can answer. A simulated outage gave me partial evidence, but client behavior across IPv4 and IPv6 remains a separate question.

For a repeatable lab exercise I would use disposable clients and a local test zone. I would compare a fresh lookup with both resolvers available, then with each resolver unavailable in turn. A new test name per request avoids mistaking a cached answer for successful failover. I would record which resolver answered, the time to first answer and any client-visible error.

## Power

I use Network UPS Tools to observe UPS events. Seeing the monitor running tells me little about how long equipment can stay online under load.

My first test would use simulated events in a disposable environment. A recorder would stand in for the shutdown action. I would check that a brief interruption followed by recovery cancels pending work, and that repeated low-battery events do not trigger duplicate actions.

That exercise would test the decision logic. Actual battery runtime, physical wiring and successful shutdown under load require separate validation.
