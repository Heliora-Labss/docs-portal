# INC-3341 — dashboard session drops

## Summary
fleet-dashboard users were logged out every ~5 minutes.

## Root cause
common-go `auth.Client.Token` has no token cache (see TODO in
common-go/auth/client.go); every API call re-authenticates against
auth-service, which rate-limits after the burst.

## Follow-ups
- [ ] common-go: implement token cache (HEL-227 owner: krueger)
- [ ] k8s-platform: raise auth-service rate limits temporarily
