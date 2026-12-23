# Quick Reference Guide — Platform Operator

**Login Account (Local Training):** `dev.platform`

## Key Steps
1. **Chapter 1: Role & Control-Plane Scope** — The Platform Operator manages tenant provisioning, lifecycle transitions, Keycloak account controls, commercial subscriptions, and module activation gates without accessing patient records.
2. **Chapter 2: Login & Platform Navigation** — Sign in as a Platform Operator. Notice the sidebar only displays Platform control-plane pages; clinical and patient menus are intentionally absent.
3. **Chapter 3: Tenant Lifecycle & Entitlements** — Create a new tenant in Provisioning state, issue the initial Tenant Administrator invitation, activate the tenant once accepted, and keep M22, M23, M38, and M39 gated until approved.
4. **Chapter 4: Practical Provisioning Scenario** — Inspect active tenants, review entitlement statuses, and verify observability health metrics.
5. **Chapter 5: Common Mistakes & Boundaries** — Never attempt to bypass tenant isolation or enable restricted modules without documented approval evidence.
6. **Chapter 6: Daily Operations** — Monitor tenant onboarding requests, review platform telemetry, and sign out after completing control-plane work.
7. **Chapter 7: Summary** — You can now safely provision and govern HeapCare tenants while maintaining strict privacy boundaries.
