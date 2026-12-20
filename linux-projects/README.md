
## Kali VM observed state (2026-12-20)

VMware Tools reported running for the user-started Kali guest at `192.168.91.128` on NAT. A narrow host-to-guest TCP check of ports 22, 80, 443, 3000, and 8080 found each closed or filtered. No other IP was checked. The guest shell was not accessed because no VM console session or guest credentials were available; no target app/service is currently exposed. See `evidence/kali-reachability.json`.
