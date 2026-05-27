# BOA Migration POC: UFT One Native Python Execution Framework

## 📌 Project Overview
This repository contains the Proof of Concept (POC) framework engineered for the Bank of America (BOA) automation migration initiative. The primary objective is to evaluate the feasibility of transitioning legacy UFT VBScript automation to a **native Python execution model** entirely within the OpenText UFT One ecosystem.

By leveraging UFT's native Python engine, this framework replaces rigid VBScript with a dynamic, data-driven Python orchestrator that natively interacts with legacy Object Repositories (`.tsr`) and Windows GUI elements (WPF/.NET).

## 🏗️ Framework Architecture
The framework is built on a modular, keyword-driven architecture powered by Python:

1. **Master Execution Engine (`Action1`):** A clean Python script running natively inside UFT that handles initialization, data parsing, and test orchestration.
2. **Relational Data Parsing (`Master_TestData.xlsx`):** Utilizes `openpyxl` to parse complex relational data across multiple Excel sheets in a fraction of the time required by legacy COM-based VBScript.
3. **Dynamic XML Flow Control:** Execution paths are dynamically mapped using XML templates, allowing workflow modifications without altering the core codebase.
4. **Python UI Library (`flight_app_functions.py`):** Modular Python functions mapping directly to application keywords, executing UI actions via the native UFT bridge.
5. **Legacy Object Repository (`Flight_OR.tsr`):** Reuses existing UFT Object Repositories to preserve historical asset investments.

## 📂 Directory Structure
* **`ExecutionEngine/`**: Contains `Working/` and `Completed/` folders for real-time state tracking and execution logs.
* **`InputFlowTemplates/`**: XML files defining the keyword execution sequences.
* **`Libraries/`**: Custom Python function libraries (`flight_app_functions.py`) mapped to UI steps.
* **`ObjectRepository/`**: Legacy UFT `.tsr` files for the Flights GUI.
* **`TestData/`**: Relational Excel test data driving the framework.
* **`UFT_Driver_Test/`**: The UFT test shell containing the native Python orchestrator script (`Action1`).

## ⚙️ Prerequisites & Environment Setup
To execute this framework natively, the environment must strictly adhere to the 32-bit constraints of the UFT COM architecture.

* **OS:** Windows 64-bit
* **Application:** OpenText UFT One (v26.1+)
* **Python Runtime:** Python 3.10 (Strictly **32-bit** / WoW64 subsystem)
* **Required Libraries:** `openpyxl`, `uft`

**Environment Configuration:**
1. Install Python 3.10 (32-bit) to `C:\Program Files (x86)\Python310-32`.
2. Inside UFT One, navigate to **Tools > Options > GUI Testing > Python** and explicitly set the executable path to the 32-bit Python environment.
3. Install dependencies via the 32-bit pip module:
   `"C:\Program Files (x86)\Python310-32\python.exe" -m pip install openpyxl`

## ⚠️ Known Environmental Limitations (UFT 26.1 CE)
*Note:* During the POC formulation, a severe packaging defect was identified in the UFT 26.1 Community Edition installer. The native `uft` Python bridge package (`.whl`) is frequently missing from the deployment payload. To run this framework flawlessly, ensure your Enterprise UFT installation has successfully deployed the `\bin\Python\` directory and installed the module into the 32-bit Python environment.