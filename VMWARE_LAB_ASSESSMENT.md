# Local VM Read-Only Assessment

<!-- تعليق عربي: الفحص قرأ إعداد VMware فقط؛ لم يشغّل الجهاز ولم يغير إعداد الشبكة. -->

Assessment date: 2026-12-20

## Observed

- VMware Workstation and `vmrun.exe` are installed.
- One powered-off VM was found: Kali Linux 2026.2.
- VM configuration requests 4 virtual CPUs and 4096 MB RAM.
- `ethernet0.present = TRUE` and `ethernet0.connectionType = nat`.
- No running VMs were reported by `vmrun list`.
- The desktop screenshot showed RAM at 86% and C: at 118.7/120.0 GB used.
- The VM directory is on D:. Its configuration references multiple VMDK files.

## Safety decision

The Kali VM was not started. NAT allows outbound connectivity and is not an isolated target network. No vulnerable target VM was found in the searched common locations. Starting a 4 GB VM while the screenshot shows high memory pressure could make the host unstable. No VM configuration, snapshots, or virtual disks were changed.

## What this VM can support

Kali is an analyst workstation, not itself a vulnerable target. Useful safe next steps require a separate intentionally vulnerable target on a host-only/private VM network, a snapshot, and sufficient available RAM/disk. A NAT interface should not be used to scan external systems.

## Next safe setup

1. In VMware, inspect available memory and free disk space.
2. Create/confirm a snapshot before any lab changes.
3. Obtain an intentionally vulnerable training target from its official source and verify its integrity.
4. Configure both analyst and target NICs on a private host-only/custom VMnet with no external uplink; verify their addresses from the VM console.
5. Keep targets powered off until the private network and snapshot are confirmed.
6. Run tools only against the target's private lab address and preserve sanitized output.

## Not performed

No Kali boot, package installation, target import, network change, port scan, exploitation, privilege escalation, or external connection was performed. No vulnerability result is claimed.
