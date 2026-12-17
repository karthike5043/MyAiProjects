# Production Engineering Portfolio

A hands-on portfolio of small projects for server operations, reliability, monitoring, incident response, and safe automation. The examples are designed to be understandable and reviewable; production-changing actions require a deliberate operator step.

## Roadmap

| # | Project | What it demonstrates | Status |
| --- | --- | --- | --- |
| 1 | [Windows Server inventory and approved patching](01_windows_server_inventory/README.md) | PowerShell, OS/firmware inventory, local reports, Windows Update and application upgrade guardrails | Starter built |
| 2 | [Supermicro server health with SuperDoctor 5](02_supermicro_health/README.md) | Reading health reports and translating temperature, fan, power-supply, and service signals into a small health summary | Planned |
| 3 | [MegaRAID health on Windows with StorCLI / LSI Storage Authority](03_megaraid_windows_health/README.md) | Collecting controller, virtual-drive, physical-drive, cache, and event status; reporting health without changing RAID configuration | Planned |
| 4 | Service-level objective and error-budget calculator | Turn availability measurements into an SLO view and remaining error budget | Planned |
| 5 | Synthetic HTTP/API monitor | Make lightweight scheduled checks and report latency, status codes, and failures | Planned |
| 6 | Deployment and canary health gate | Compare a small canary group against baseline signals before a rollout continues | Planned |
| 7 | Incident timeline and postmortem helper | Convert timestamped events into a clear incident timeline and follow-up list | Planned |
| 8 | TLS certificate expiry monitor | Find certificates nearing expiry and produce actionable reminders without exposing private keys | Planned |
| 9 | Backup and restore verification | Check backup freshness and validate a restore in a disposable test location | Planned |
| 10 | Capacity and disk-growth forecaster | Use historical measurements to estimate capacity risk and show assumptions | Planned |

## Vendor software and licensing notes

Project 2 uses **Supermicro SuperDoctor 5 (SD5)**, which is a Supermicro product, not a Broadcom product. Supermicro's download page says no license key is required; that does not make SD5 open-source or grant rights to republish its code or installer. The portfolio will contain our own reader/reporting code, not a copied SD5 installer or binary. Check the vendor terms and hardware support for the exact server before using it.

Official references: [Supermicro SD5 download and support page](https://www.supermicro.com/en/support/resources/downloadcenter/smsdownload?mlg=0), [Supermicro FAQ on downloading SD5](https://www.supermicro.com/en/support/faqs/faq.php?faq=21423), and [Supermicro SD5 command-line/web interface overview](https://www.supermicro.com/en/support/manuals/product/system/sys-e100-14am/Content/software/superdoctor-5.htm).

Project 3 uses Broadcom's MegaRAID management tools. Broadcom identifies LSI Storage Authority (LSA) and StorCLI as MegaRAID management options. StorCLI is distributed under Broadcom's download license; that is not the same as an OSI open-source license. We can publish our own wrapper and parser while requiring the user to obtain the vendor tool from Broadcom and accept its terms directly. Do not commit the vendor binary or firmware files to this repository.

Official references: [Broadcom's MegaRAID monitoring tool guidance](https://www.broadcom.com/support/knowledgebase/1211161493922/snmp-support-for-megaraid), [StorCLI reference manual](https://docs.broadcom.com/doc/12352476), and [Broadcom's StorCLI firmware-upgrade guidance](https://www.broadcom.com/support/knowledgebase/1211161498288/what-do-i-need-to-do-to-upgrade-the-firmware-on-my-lsi-megaraid-).

Both projects start with **read-only collection**. Configuration changes, disk operations, and firmware flashing are outside the initial scope. Firmware compatibility must be confirmed against the exact controller, server, and vendor guidance before a separately approved maintenance procedure.

## Working style

1. Start with a read-only collector and inspect its output.
2. Keep host reports local and out of Git; inventory can contain asset and network identifiers.
3. Add changes only with an explicit target, a preview, a maintenance window, and a rollback plan.
4. Prefer vendor documentation and supported tools over undocumented commands.

