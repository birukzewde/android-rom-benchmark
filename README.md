
Android ROM Battery Benchmark

A lightweight Python script to measure and compare battery drain across Android custom ROMs.

Features

• Calculates total battery percentage used
• Calculates hourly discharge rate (%/hr)
• Estimates theoretical full-charge endurance
• Validates battery percentages and test duration inputs
• Zero external dependencies (standard library only)

Requirements

• Python 3.8+

Usage

Clone the repo:
bash
git clone https://github.com/birukzewde/android-rom-benchmark.git
cd android-rom-benchmark
Use code with caution.
Run the script:
bash
python3 benchmark.py
Use code with caution.
Follow the prompts to enter the ROM name, starting battery %, ending battery %, and test duration in minutes.

How It Works

Discharge Rate
text
(Starting Battery % - Ending Battery %) / Test Duration in Hours
Use code with caution.
Estimated Endurance
text
100 / Discharge Rate
Use code with caution.
Note: Endurance is a linear estimate. Real-world battery life depends on screen brightness, workload, temperatures, and background tasks.

Why I Built This

I needed a quick, consistent way to log and compare battery drain while testing different custom ROMs on my devices.

Author

Biruk Zewde
• GitHub: @birukzewde
• X: @Biruk_lin
