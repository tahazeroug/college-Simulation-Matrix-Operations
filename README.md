## Project Overview

This project implements a matrix-based simulation system using Python. It combines core linear algebra operations with a graphical interface to allow dynamic user interaction.

---

## Architecture

The system is divided into two independent layers:

### 1. Core Logic (`matrix_operations.py`)
Contains all mathematical operations:

- Matrix addition
- Matrix multiplication
- Matrix subtraction
- Matrix × vector multiplication
- Vector addition

Design rules:
- Pure functions (no GUI dependency)
- Input validation enforced before computation
- Standard nested-loop implementations (no external libraries)

---

### 2. Interface (`gui.py`)
Built using `tkinter`.

Responsibilities:
- Collect user input (matrices and vectors)
- Dynamically generate input fields based on dimensions (P, T)
- Trigger computations
- Display results in separate windows

---

## Data Model

| Element | shape |
|------|------|
| M1, M2, M3 | (P × T) |
| S | (1 × T) |
| I | (P × 1) |
| K | (P × 1) |

---

## Implemented Features

### Basic Operations
- Matrix addition
- Matrix multiplication

### Simulation Pipeline
1. Compute:
`M3 = M2 - M1`
2. Compute:
`K = I + (M3 × Sᵀ)`

---

## GUI Behavior

1. User sets:
- P (rows)
- T (columns)

2. Click **Generate All**
- Creates:
  - `M1`, `M2` matrices
  - `S` vector (row)
  - `I` vector (column)

3. Operations:
- Add / Multiply → direct result
- Compute `M3` → intermediate matrix
- Compute `K` → final vector (depends on `M3`)

---

## Validation Rules

- Matrices must match dimensions for addition/subtraction
- Multiplication requires compatible shapes
- Vector `S` must have length T
- Vector `I` must have length P
- `M3` must be computed before `K`

---

## Implementation Notes

- Data stored as Python lists (2D lists for matrices, 1D/column lists for vectors)
- Dynamic UI generation via loops
- Results displayed using secondary windows (`Toplevel`)
- Global state used only for `M3` persistence between steps

---

## Conceptual Model

The system follows a deterministic transformation pipeline:

`(M1, M2) → M3`

`(M3, S, I) → K`

This structure reflects a simplified simulation model based on linear algebra operations.