---
runs: 3
max_turns: 15
allowed_tools: [Read, Glob, Grep, Skill]
disallowed_tools: [Agent, Task, TaskStop]
tags: [grill-architecture, positive, dotnet]
---

Use grill-architecture. Planning a slice that reads the current fulfillment reference for a dispatched order from the external fulfillment system. My plan: add an interface `IFulfillmentApiClient` in `Sales/Acme.Sales.Application/Features/Inbox/` with one method `Task<OrderRefDto> GetOrderRef(Guid orderId)`, returning `OrderRefDto(string RefNo, string Status)`. The Application handler calls it directly. The concrete `FulfillmentApiClient` lives in `Infrastructure/Fulfillment/` and does the HTTP call plus maps the response. Grill the architecture before I build it.
