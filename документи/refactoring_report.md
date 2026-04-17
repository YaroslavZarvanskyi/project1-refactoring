
# Refactoring Analysis Report

## 1. Identified Code Smells
The `original_code.py` contained the following structural issues:
1.  **Long Method**: The `p_o` function handled calculations, business logic, and output.
2.  **Bad Names**: Function and variable names like `p_o`, `d`, `i['p']` were non-descriptive.
3.  **Magic Numbers**: Tax rates and shipping costs were hardcoded as literals.
4.  **Duplicated Code**: Logic for percentage calculations was repeated.
5.  **Primitive Obsession**: Customer data was handled as a raw list instead of an object.
6.  **Dead Code**: Presence of the `unused_var` variable.
7.  **Complex Conditionals**: Nested `if` statements for shipping logic.
8.  **Data Clump**: Customer attributes were always passed together but not grouped.
9.  **Lack of Type Hinting**: No information about expected data types.
10. **Feature Envy**: The main function was too involved in the internal structure of the `items` dictionary.

## 2. Applied Refactoring Techniques
The following techniques were implemented in `refactored_code.py`:

| Technique | Description | Impact |
| :--- | :--- | :--- |
| **Extract Class** | Created the `Customer` dataclass. | Improved data organization and encapsulation. |
| **Extract Method** | Split `p_o` into `calculate_subtotal`, `apply_taxes`, etc. | Enhanced readability and testability. |
| **Rename Method/Variable** | Changed `p_o` to `process_order` and improved variable naming. | Made the code self-documenting. |
| **Replace Magic Number** | Introduced `TAX_RATES` and `SHIPPING_COST` constants. | Easier to update business rules in the future. |
| **Decompose Conditional** | Used guard clauses and ternary operators in shipping logic. | Reduced cyclomatic complexity. |
| **Introduce Parameter Object**| Grouped customer data into a single object. | Simplified method signatures. |
| **Remove Dead Code** | Deleted the `unused_var`. | Cleaned up the codebase. |
| **Replace String Concatenation**| Used f-strings for output. | Improved performance and clarity. |
| **Introduce Type Hinting** | Added Python type annotations. | Improved IDE support and bug prevention. |
| **Consolidate Duplicate Fragments**| Used dictionary mapping for taxes and discounts. | Reduced code duplication. |

## 3. Comparative Metrics

| Metric | Original Code | Refactored Code | Change |
| :--- | :--- | :--- | :--- |
| **Lines of Code (LOC)** | ~40 | ~90 | Increased (due to classes/docs) |
| **Functions/Methods** | 1 | 8 | +7 |
| **Cyclomatic Complexity** | High (Nested IFs) | Low (Single-purpose methods) | Significant Improvement |
| **Unit Test Pass Rate** | 100% | 100% | No regressions |

## 4. Visual Comparison
- **Before**: A single block of code where a change in tax logic required searching through the entire function.
- **After**: Logic is centralized. To change a tax rate, you only update the `TAX_RATES` dictionary at the top of the file.

## 5. Conclusion
The refactoring process successfully transformed the code into a professional-grade script. While the total number of lines increased, the **maintainability**, **scalability**, and **readability** of the code have improved significantly.
