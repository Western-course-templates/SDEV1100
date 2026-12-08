# Test plan: inventory.py

| Test ID | Requirement | What is being tested | Input | Expected result |
|---|---|---|---|---|
| T1 | R1 | New item name is cleaned up | add_item(inv, "  Notebook ", 10, 2.50) | inv has key "notebook" with qty 10, price 2.5 |
| T2 | R3 | Zero quantity is rejected | add_item(inv, "eraser", 0, 1.00) | ValueError |
| T3 | | | | |
