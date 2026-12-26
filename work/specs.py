import json
W26=["**Troubleshot** customer-reported **PCIe signal-integrity** discrepancies in AI server systems by cross-referencing system topology and design specifications in **Excel**, identifying inconsistencies for engineering follow-up.",
"**Improved** GPU signal-path **design verification** for AI data-center servers by developing **OrCAD Capture** signal-mapping workflows, increasing verification efficiency by **30%**.",
"**Collaborated cross-functionally** with Power, Signal Integrity, and Thermal teams to coordinate system-level **hardware design** decisions and resolve cross-disciplinary issues, supporting end-to-end AI server development."]
W25=["**Led end-to-end validation** of Riser Cards and **AI server architectures**, from design verification through factory bring-up, by analyzing test results and **failure modes**, improving troubleshooting efficiency and creating documentation for team knowledge transfer.",
"**Synthesized** complex technical information into **client-ready visualizations** using **Python** and **draw.io**, translating engineering concepts into clear communication for Tier-1 Cloud Service Providers and facilitating design decisions.",
"**Presented** technical achievements to the **CEO, Vice Presidents, and Directors** across all functional groups as the **first intern** to deliver a final project presentation, showcasing engineering results to executive leadership."]
TA="Guided **50+ students** in analog/digital circuit design, **hardware debugging**, and **MATLAB**-based analysis, streamlining hands-on lab workflows and reducing average lab completion time by **25%**."
SAR=("8-bit SAR ADC","Analog/Mixed-Signal IC Design","Purdue University",
["Designed an **8-bit SAR ADC** in **Cadence Virtuoso**, integrating an edge-pursuit comparator, R-2R DAC, sample-and-hold circuit, and **Verilog** control logic, targeting 10 MS/s sampling.",
 "Performed circuit-level analysis and **troubleshooting** across analog and digital submodules, targeting **sub-2 mW** power through low-power design techniques."])
STM=("STM32 Voice Memo Recorder","Embedded Systems Design","Purdue University",
["Developed **embedded C firmware** for an **STM32** audio recorder, integrating ADC/DAC, DMA, SPI-based SD-card storage, and a TFT LCD, and debugging hardware-software integration end to end."])
USB=("USB Full-Speed Bulk-Transfer Endpoint","Digital IC Design","Purdue University",
["Designed the **SystemVerilog** TX path and 64-byte data buffer for a team-built USB endpoint, verifying in **QuestaSim** and synthesizing in **Synopsys Design Compiler** to reach a 0.80 ns buffer delay.",
 "Authored the **verification plan** and project **README**, documenting design intent and verification results for team integration."])
HIL=("HILEOS / APHI-Glass","Semiconductor Fabrication Research","Purdue University, Birck Nanotechnology Center",
["Co-founded a **2.5D heterogeneous integration** research effort, experimentally evaluating glass-substrate fabrication, epoxy backfilling, and conductive-interconnect processes; contributed to an **IEEE research paper**."])
lam=dict(skills=[("Circuit Design & Validation",["Schematic Capture","PCB Design Tools","Circuit Validation","Oscilloscope Debugging"]),
("Analog & Digital Design",["Analog/Mixed-Signal IC Design","Verilog","SystemVerilog","RTL Design","QuestaSim"]),
("EDA & Simulation Tools",["OrCAD Capture/Allegro","Cadence Virtuoso","KiCad","Synopsys"]),
("Programming",["Python","MATLAB","C","C++","Linux"])],w26=W26,w25=W25,ta=TA,projects=[SAR,STM,USB,HIL])
lm=dict(skills=[("Circuit Card Design & Test",["Schematic Capture","PCB Design Tools","Circuit Validation","Oscilloscope Debugging"]),
("EDA & Simulation Tools",["OrCAD Capture/Allegro","Cadence Virtuoso","KiCad","QuestaSim","Synopsys"]),
("Digital & Analog Design",["Verilog","SystemVerilog","VHDL","RTL Design","Analog/Mixed-Signal IC Design"]),
("Programming",["Python","MATLAB","C","C++","Linux"])],w26=W26,w25=W25,ta=TA,projects=[SAR,STM,USB])
TQ=("TalonQuant","Python Quantitative Research Platform","Independent Project",
["Built a **Python** U.S. equities research platform with an **AI coding agent**, enforcing realistic transaction costs, look-ahead-bias safeguards, and out-of-sample validation to support rigorous strategy evaluation.",
 "Developed an **interactive dashboard** to explore and visualize research results."])
SP=("Semiconductor Reliability in Space","Quantum Semiconductors Research Project","Northwestern University",
["Built an interactive web-based **radiation-effects explorer** (HTML/JavaScript) with an **AI coding agent**, modeling charge collection in bulk CMOS, SOI, and guard-ring devices to quantify radiation-hardening trade-offs."])
CPU=("Pipelined RISC-V CPU","Computer Architecture","Northwestern University",
["Designed a **5-stage pipelined RV32I CPU** in structural Verilog with full forwarding, a one-cycle load-use stall, and EX-stage branch resolution, passing **129/129** public trace tests in Icarus Verilog."])
ai=dict(skills=[("Programming",["Python","C","C++","MATLAB","Linux","Git"]),
("AI & Machine Learning",["AI/ML Fundamentals","AI-Assisted Development","AI-Assisted Research & Analysis"]),
("Validation & Debugging",["Hardware Validation","Failure-Mode Analysis","Oscilloscope Debugging"]),
("Embedded & Digital Design",["Verilog","SystemVerilog","RTL Design","QuestaSim"])],w26=W26,w25=W25,ta=TA,projects=[TQ,SP,CPU,STM])
for n,s in (("lam",lam),("lm",lm),("ai",ai)): json.dump(s,open(n+".json","w"))
