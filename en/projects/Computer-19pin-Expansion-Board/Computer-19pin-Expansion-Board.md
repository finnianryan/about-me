
A full-speed 1-to-4 USB 3.0 19-pin hardware expansion board

---

**Open-Source Notice**: This hardware design is currently still under iteration and not yet fully stable, and the project files contain personal/private information. Therefore, it is **not open-sourced at this time** (schematics, PCB source files, and manufacturing packages are not publicly released). Thank you for your understanding.

---

### Project Background

To address the scarcity of internal USB 3.0 19-pin headers on mainstream PC motherboards and the bandwidth bottlenecks of conventional single-chip hub solutions, I designed an internal 1-to-4 full-pinout USB 3.0 expansion board capable of simultaneously driving 8 independent USB 3.0 logical ports at full speed.

---

### System Architecture & Specifications

- **Form Factor & Stackup**: `80.00 mm × 40.00 mm` PCB outline (4-layer board using the `JLC04161H-3313` impedance-controlled stackup).
- **Dual-Controller Parallel Architecture**: Leverages the two independent USB 3.0 physical signal channels native to a standard 19-pin header by implementing a **dual GL3510 (QFN-64 + EPAD) parallel topology**. Each controller handles one upstream channel and expands it into two downstream 19-pin headers, turning 1 physical upstream 19-pin header (`J1`) into 4 full-pinout downstream 19-pin headers (`J2–J5`) without single-chip bandwidth contention or speed degradation.
- **Dual-Path Power Architecture**:
  - **SATA 15-pin Auxiliary Power (`J6`)**: Delivers reliable 5V power for concurrent high-power internal peripherals such as AIO cooler LCD displays and RGB controllers.
  - **Direct Motherboard 19-pin Power (New in V3)**: Supports drawing power directly from the motherboard 19-pin header via a Schottky diode isolation path, enabling plug-and-play operation under standard loads without requiring an external SATA power cable.

---

### Circuit & High-Speed PCB Design

- **USB 3.0 SuperSpeed (5 Gbps) Signal Integrity**:
  - Both GL3510 controllers are placed at a **45° rotation** to shorten high-frequency differential fan-out traces and minimize intra-pair skew.
  - Enforces strict differential impedance control and length matching for USB 3.0 TX/RX pairs, with reference plane cutouts beneath the `0603 100nF X7R` AC coupling capacitor pads to reduce parasitic capacitance.
  - Maintains an **unbroken Inner1 GND reference plane** and avoids split-plane crossings for high-speed traces, paired with dense stitching/return ground vias (return path ≤ 1.0 mm) around layer transitions and critical nodes to minimize crosstalk and return-path impedance.
- **Power Isolation & Multi-Stage Protection (Enhanced in V3)**:
  - **Physical Reverse-Current Isolation**: Uses Schottky diodes (`SS34`) to isolate and decouple the motherboard 19-pin rail from the onboard SATA auxiliary power rail, preventing backfeeding damage under fault conditions.
  - **Overcurrent & Surge Protection**: Equips each downstream `VBUS` channel with a `PPTC` resettable fuse and transient voltage suppressor (TVS) protection, paired with low-ESR bulk and decoupling capacitors to improve hot-plug voltage stability and surge immunity.
  - **Peripheral Tuning**: Fine-tuned reset voltage dividers, crystal load capacitance matching, and `VBUS` detection divider voltage margins to ensure reliable power-up sequencing and clock/eye-diagram stability.

---

### Hardware Revision History

#### V1 (Initial Version · Outsourced Layout)

- **Status**: Fabricated (failed bring-up)
- **Issues Identified**:
  - The first-pass PCB was outsourced and exhibited numerous layout and routing issues.
  - Incorrect 19-pin header footprint definition.
  - The hub controllers failed to activate and could not enumerate properly.

![[v1.jpg]]

---

#### V2 (Independent Redesign · Hardware Verified)

- **Status**: Fabricated and bench-tested
- **Key Improvements**:
  - I took over the design and independently rebuilt the entire PCB from scratch.
  - Fixed and optimized the 19-pin header footprint and improved high-speed differential pair routing.
  - Significantly reduced the overall PCB dimensions and resolved the initial power-stage heating issue.
- **Remaining Issues**:
  - Bench testing revealed chip short-circuiting, highly unstable controller activation, and abnormal overheating.

![[v2.jpg]]

---

#### V3 (Deep Optimization · Pending Fabrication & Testing)

- **Status**: PCB layout completed, **not yet fabricated or tested**
- **Optimizations & New Features**:
  - Systematically addressed the root causes of V2's chip short-circuiting, unstable activation, and abnormal overheating.
  - **Added Power Protection Circuitry** (overcurrent, reverse-current isolation, and surge protection) to improve overall power reliability and safety.
  - **Added Direct Motherboard 19-pin Bus-Powered Mode**: Works directly by plugging into the motherboard 19-pin header under typical loads, without requiring a mandatory SATA auxiliary power connection.

![[v3.png]]