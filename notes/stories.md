# Engineering notes

[Home](../README.md) · [Diagram index](diagrams.md)

## A better video can lose the subtitles

**Library review.** A candidate replacement ranked below the copy already in the library. The existing copy had European Portuguese subtitles. I kept it. If I had checked only whether the import completed, I would have missed the reason for the rejection.

A related problem appears while a translation is running. The video might change or a Portuguese track might arrive. The [subtitle worker](projects.md#portuguese-subtitles) checks again before writing. I verified those checks in the code. A controlled race test is still on the list.

## Both DNS servers answered. Would a client switch?

**Direct checks.** I selected each resolver explicitly and checked an allowed name and a blocked name over IPv4 and IPv6. Both answered. Selecting a server manually bypasses the very decision I wanted to observe.

The [next test](continuity.md#dns) leaves DNS selection to a disposable client and uses a fresh name for each lookup. That removes a cached answer as an explanation for success.

## Two wrong orders, one correct total

**Migration and simulation.** After a PostgreSQL restore I checked the table counts. To explore what that missed, I copied two synthetic orders into SQLite and shifted one cent from one order to the other. The total and row count both passed. Comparing the amounts by order ID caught the error.

[Run the example](recovery.md). The changed orders are synthetic. I did not observe this corruption in the migration.

## One queued event, two effects

**Delivery simulation.** My integration stores pending events in SQLite. A unique queue entry still leaves a gap between the receiver acting and the sender recording success.

I simulated a lost acknowledgement. The plain receiver acted twice. A receiver that remembered the ID acted once across two attempts. [Run both cases](events.md). The experiment doesn't establish that the real destination supports idempotency.

## Four printed parts and one shared shelf

**Physical build.** Keeping the patch leads short makes the front easy to reach but hides some switch LEDs. The [build log](build.md) explains how four printed panels leave the lower half available for the NAS and Wi-Fi unit.
