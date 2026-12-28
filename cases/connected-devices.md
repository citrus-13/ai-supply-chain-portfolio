# Connected devices — permission-aware integration

## Business problem
A distributed device may expose state and commands through separate interfaces. A useful integration needs reliable state with explicit authority for physical actions.

## Approach
- Local interface for authorised device status queries.
- Distinct read-only and command paths, with preview and human confirmation.
- Design for event feedback, control boundaries, error handling and state verification.

```mermaid
flowchart LR
    A[Device status] --> B[Authorised connector]
    B --> C[Local status view]
    C --> D{Operator confirmation}
    D -->|Not authorised| E[No action]
    D -->|Authorised| F[Request command]
    F --> G[Read back state]
```

## Evidence and limits
Online / battery status was observed during a supervised session. Live video, autonomous point navigation and object identification have **not** been verified and are not presented as shipped functionality. No endpoint, credentials, device identity, household images or actual control implementation are published. This is a case study of integration and permission design, not an invitation to control a device.
