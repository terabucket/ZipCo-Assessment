   # Package Sorting Function

   This project provides a function to classify packages based on their dimensions and mass.

   ## Usage

   The `sort` function categorizes packages into three stacks:
   - **STANDARD**: Neither bulky nor heavy.
   - **SPECIAL**: Either bulky or heavy.
   - **REJECTED**: Both bulky and heavy.

   ### Conditions
   - **Bulky**: Volume ≥ 1,000,000 cm³, or any dimension ≥ 150 cm.
   - **Heavy**: Mass ≥ 20 kg.

   ## Getting Started

   1. Clone the repository.
   2. Ensure Python is installed.
   3. Install any dependencies listed in `requirements.txt`.

   ## Running the Tests

   Run tests using:
   ```bash
   python -m unittest test_sorter.py
   ```

   ## Additional Information

   Dimensions and mass must be positive numbers. Invalid inputs will raise an error.