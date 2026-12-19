# VMware and Kali Lab Setup Plan

<!-- تعليق عربي: ده تجهيز إرشادي؛ لم أغيّر VMware لأن الحالة الحالية غير آمنة للتعديل من غير استعادة يدوية. -->

## What was observed

- VMware Workstation is installed.
- Kali Linux 2026.2 VM is stored under `D:\kali-linux-2026.2-vmware-amd64\...`.
- VM requests 4 GB RAM and its NIC is configured as NAT.
- `vmrun list` reported no running VM, but the VM directory contains `.lck`, `.vmss`, `.vmem` (4 GB), and a VMware dump file.
- The desktop screenshot showed 86% RAM usage; C: had about 1 GB free at the latest check.

## Do not do yet

Do not delete `.lck`, `.vmss`, `.vmem`, or dump files manually. Do not start a second copy of this VM or change its networking while its state is unclear. These files may represent a suspended/crashed VM and could contain unsaved state.

## Safe recovery checklist (manual VMware UI)

1. Close applications you do not need and free disk space on C: without deleting VM state files.
2. Open VMware Workstation and inspect the Kali VM status. If it offers **Resume**, record the exact message and verify the VM path before choosing. If it offers **Take Ownership**, do not accept until the original VMware process is confirmed closed and a backup exists.
3. If unsure, copy the complete VM folder to a disk with ample free space before attempting recovery. The present D: has about 42 GB free; verify actual folder size and copy completion first.
4. After the guest boots, record `uname -a`, `cat /etc/os-release`, `ip -brief address`, and `ip route`. Do not scan anything yet.
5. For a pentest lab, create a separate deliberately vulnerable target VM from its official source. Take a powered-off snapshot.
6. Configure a dedicated VMware **Host-only** network/custom VMnet for Kali and target. Do not use Bridged. NAT gives outbound connectivity; do not treat it as target isolation.
7. Verify both guests receive addresses only on the private VMnet and can communicate with each other. Keep the target from reaching the Internet. Document the subnet and two guest IPs privately; redact before publishing.
8. Only after network isolation, snapshot, and authorization are confirmed, run a small scoped test against that target IP.

## Resource guidance

A 4 GB Kali VM is configured. The host previously showed high RAM pressure and very low C: free space. Do not add a Windows Server/domain controller VM until RAM and disk capacity are verified. Avoid snapshots on a nearly full disk.

## Tools and download status

A direct attempt to fetch the official VirtualBox installer was blocked by the environment's outbound network policy. No package was installed and the Kali guest was not booted. Prefer official vendor/distribution sources and verify checksums/signatures on the host when downloading.

Open [EXECUTION_STATUS.md](../EXECUTION_STATUS.md) for what was actually executed and [VMware/Kali read-only assessment](../VMWARE_LAB_ASSESSMENT.md) for the read-only assessment and next steps.

