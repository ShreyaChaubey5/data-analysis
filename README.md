# Data Cleaning & Pipeline Automation: E-Commerce Operations

## 📌 Project Overview
In real-world data tracking, operational pipelines often suffer from structural human errors, missing entries, and incompatible formatting. This project implements an automated data cleaning script using **Python**, **Pandas**, and **NumPy** to ingest raw, messy transaction records and transform them into a standardized, error-free dataset optimized for downstream Business Intelligence (BI) tools and analytics.

---

## 🛠️ Data Integrity Issues & Solutions

The pipeline automates the cleanup of the following data irregularities found in the source:

*   **Duplicate Records:** Identified and dropped structural row redundancies (e.g., duplicated `Order ID: 1001` entry) to guarantee transaction uniqueness.
*   **Missing Customer Information:** Evaluated text attributes and systematically imputed missing emails with a standard placeholder value (`abc@gmail.com`).
*   **Data Boundary Violations:** Handled invalid negative numbers in the `Quantity` metric (e.g., `-1.0`) by applying lower-bound numerical clipping (`clip(lower=0)`).
*   **Sequential Track Gaps:** Handled missing tracking numbers by leveraging numerical interpolation (`interpolate()`) to restore structural timeline accuracy.
*   **Imputation of Continuous Values:** Replaced empty metric data points within `Quantity` using the computed dataset mean sequence.
*   **Temporal Inconsistencies:** Converted disparate date inputs to a clean, standardized format and deployed forward-fill propagation (`ffill()`) to fix blank dates.

---

## 📊 Pipeline Transformation (Before & After)

Below is a snapshot of how the actual raw dataset rows were dynamically handled and cleaned by the pipeline:

### Raw Input Data Snippet (`unclean_data.xlsx`)
| Order ID | Product | Quantity | Price | Date | Customer Email | Note / Issue |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `1001.0` | Widget A | 5.0 | 10.5 | 2023-01-15 | john@example.com | **Duplicate Base Row** |
| `1001.0` | Widget A | 5.0 | 10.5 | 2023-01-15 | john@example.com | **Duplicate Entry (Dropped)** |
| `1003.0` | Gadget B | `NaN` | 25 | 2023-01-16 | `NaN` | Missing Qty & Missing Email |
| `1005.0` | Widget A | `-1.0` | 10.5 | 2023-01-18 | alice@example.com | Negative Quantity Boundary Error |
| `NaN` | Gadget B | 1.0 | 25 | `NaT` | missing@email.com | Missing Order ID & Blank Date |

### Cleaned Output Data Snippet (`cleaned.xlsx`)
| Order ID | Product | Quantity | Price | Date | Customer Email | Resolution Applied |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `1001` | Widget A | 5.0 | 10.5 | 2023-01-15 | john@example.com | Duplicate row isolated and eliminated |
| `1003` | Gadget B | `3.4` | 25 | 2023-01-16 | `abc@gmail.com` | Mean-imputed Qty; Default email fallback |
| `1005` | Widget A | `0.0` | 10.5 | 2023-01-18 | alice@example.com | Clipped lower numerical limit to zero |
| `1005` | Gadget B | 1.0 | 25 | `2023-01-18` | missing@email.com | Interpolated Order ID; Forward-filled Date |

---

## 🚀 Environment & Technologies Used
*   **Language:** Python 3.x
*   **Core Engineering Libraries:** Pandas, NumPy
*   **Excel Engine Integration:** OpenPyXL
