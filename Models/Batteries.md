<a id="1410"></a>
# [1410] Batteries, retention, and replacement

[Return to Index](../README.md) | [Previous Section](../Docs/Glossary.md) | [Next Section](../Resources/README.md)

Applicable models: consult the exact model/revision. Related: [battery comparison](../Docs/Comparisons.md#0309), [save timing](../Docs/Save.md#0702), [RTC diagnosis](../Troubleshooting/Real_Time_Clock.md). Reviewed 2026-12-30.

<a id="1411"></a>
## [1411] What the battery actually powers

| Family | Established role / important limit |
| --- | --- |
| I / II | Rechargeable retention-cell designs documented historically; inspect the actual circuit before choosing a replacement. II also documents RTC. |
| III | Battery-backed pending save retention and RTC in documented hardware; export before replacement. |
| IV / Reform | SRAM save retention. The old claim of a hardware RTC on these stock products is withdrawn. |
| 3-in-1 | SRAM retention, not an RTC. Tabbed/soldered batteries exist; do not assume a socket. |
| V / V Plus / Vi / Parallel | No user coin-cell retention role established in the documented stock design. |
| Original Omega | Documented early units use a tabbed/soldered CR1220 for RTC; inspect the actual board. SD save files do not depend on it for retention. |
| Original Omega DE Rev A/B | Socketed CR1025 for RTC; FRAM retains active save without a battery. |
| Air | CR1220 in documented hardware; SRAM retention and RTC. |
| Junior | Historical text documents CR1220; later holder descriptions conflict and do not establish a confirmed alternate fitted cell. Pending save/settings RAM and RTC depend on retention power; identify the actual parts. |
| Separate DE B | Chinese manufacturer BLUE specifications name a replaceable CR1025 RTC cell; fitted-cell photographs and per-batch identification remain unresolved. FRAM save retention is independent of that cell. |

Evidence and revision qualifications are in the [individual model battery sections](README.md). The original [DE manual](https://www.ezflash.cn/omegade-en.pdf) explicitly identifies CR1025 and FRAM; [Junior hardware research](https://github.com/daid/ezflashjr) explains its retention design. A generic battery table cannot establish the cell in every board produced.

The [Chinese manufacturer feature table](https://cn.ezflash.cn/) explicitly names CR1025 under the separate BLUE product. That is direct manufacturer guidance, beyond the shared original-DE manual, while a legible fitted cell and opposite-side BLUE board still need photographic confirmation. See [BLUE's battery evidence](GBA/2026_EZ-Flash_Omega_Definitive_Edition_B.md#20913).

The [photographed classic I board](../Resources/Images/Legacy.md#1561) has a readable Panasonic **VL2020** cell. The [Omega/DE board comparison](../Resources/Images/Modern.md#1571) shows the tabbed-cell versus holder arrangements. These are per-unit visual references, not universal replacement specifications. Junior's later research descriptions conflict; an empty holder or partly obscured cell does not establish a larger-cell revision. Verify the actual cell and holder before choosing a replacement.

<a id="1412"></a>
## [1412] Diagnose before replacing

If ordinary progress loads but the menu clock resets, investigate RTC retention and configuration. If a deferred SRAM save disappears after power-off while old SD saves remain, retention failure is a possibility. On FRAM designs, a flat RTC cell does not itself explain erased FRAM.

Check the actual cell marking, polarity, holder contact, and board revision. A voltage reading without load does not fully establish battery health. Do not probe a powered board with tools that can bridge contacts.

<a id="1413"></a>
## [1413] Replacement workflow

1. Complete pending save backup and export all valuable data before opening the shell.
2. Photograph the installed cell, polarity, attachment, and board markings.
3. Confirm chemistry, voltage, capacity/size, tab orientation or holder fit, and whether the circuit charges the cell.
4. For a socket, follow the holder's release method without lifting it from the PCB.
5. For a soldered cell, use a correctly tabbed replacement and suitable board-work tools, or have a technician do it. Do not solder directly to a bare coin cell.
6. Reassemble, set the clock if applicable, and test retention with a disposable save/time setting.
7. Verify external backups again before resuming normal use.

**A non-rechargeable CR cell must not be placed into an unmodified charging circuit.** Replacing a rechargeable cell because its diameter matches an online listing can be unsafe. This is particularly important for early linker carts.

The guide does not prescribe an exact replacement for an unidentified historical board. A complete PCB-to-battery inventory remains an open research task.
