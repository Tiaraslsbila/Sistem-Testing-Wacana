# Python Unit-Test Execution

Execution command: `python -m unittest discover -s src\unit_test -v`

Execution summary: **14 tests executed, 14 PASS, 0 FAIL**.

## UT-UI-01

| Attribute | Result |
| :--- | :--- |
| **Test case description** | Verify the UI-language catalog loads, starts with English, includes Arabic, and only declares valid text directions. |
| **Expected result** | The first catalog row is `en`, Arabic is present, and all directions are `ltr` or `rtl`. |
| **Actual result** | The catalog matched all three assertions. |
| **Status** | **PASS** |

## UT-UI-02

| Attribute | Result |
| :--- | :--- |
| **Test case description** | Verify malformed, empty, duplicate, invalid-code, missing-label, and invalid-direction catalog rows are rejected. |
| **Expected result** | `load_catalog()` raises `ValueError` for every malformed case. |
| **Actual result** | Every malformed case raised `ValueError`. |
| **Status** | **PASS** |

## UT-UI-03

| Attribute | Result |
| :--- | :--- |
| **Test case description** | Verify the catalog must contain English. |
| **Expected result** | `load_catalog()` raises `ValueError` when English is absent. |
| **Actual result** | The implementation raised `ValueError`. |
| **Status** | **PASS** |

## UT-UI-04

| Attribute | Result |
| :--- | :--- |
| **Test case description** | Verify disabled-language parsing removes unknown languages, English, duplicates, and blanks. |
| **Expected result** | JSON, list, and invalid input values produce the documented normalized results. |
| **Actual result** | All normalization assertions passed. |
| **Status** | **PASS** |

## UT-UI-05

| Attribute | Result |
| :--- | :--- |
| **Test case description** | Verify requested disabled languages are normalized in catalog order and case-insensitively. |
| **Expected result** | Duplicate, English, empty, and `None` inputs return the expected normalized lists. |
| **Actual result** | All assertions matched the implementation. |
| **Status** | **PASS** |

## UT-UI-06

| Attribute | Result |
| :--- | :--- |
| **Test case description** | Verify unknown or invalid-shaped disabled-language requests raise `UnknownLanguage`. |
| **Expected result** | Unknown codes are reported and dictionaries are rejected. |
| **Actual result** | `UnknownLanguage` was raised with the expected code, and invalid mapping shape was rejected. |
| **Status** | **PASS** |

## UT-UI-07

| Attribute | Result |
| :--- | :--- |
| **Test case description** | Verify enabled-language calculation always keeps English and includes newly known languages. |
| **Expected result** | English and newly catalogued languages remain enabled while explicitly disabled languages stay removed. |
| **Actual result** | Both enabled-list assertions passed. |
| **Status** | **PASS** |

## UT-UI-08

| Attribute | Result |
| :--- | :--- |
| **Test case description** | Verify language fallback uses the saved choice, then a valid fallback, then English. |
| **Expected result** | Saved valid languages are retained; invalid choices use the enabled fallback or English. |
| **Actual result** | All saved/fallback/English resolution assertions passed. |
| **Status** | **PASS** |

## UT-UI-09

| Attribute | Result |
| :--- | :--- |
| **Test case description** | Verify language labels are resolved case-insensitively and unknown codes remain visible. |
| **Expected result** | `ES` returns `Spanish`; unknown `zz` returns `zz`. |
| **Actual result** | Both label assertions passed. |
| **Status** | **PASS** |

## UT-URL-01

| Attribute | Result |
| :--- | :--- |
| **Test case description** | Verify formula-like CSV cells are spreadsheet-safe. |
| **Expected result** | Values beginning with `=`, `+`, `-`, `@`, whitespace-plus-formula, tab, newline, or full-width equals receive a leading apostrophe. |
| **Actual result** | `safe_cell()` added a leading apostrophe to every tested formula-like value. |
| **Status** | **PASS** |

## UT-URL-02

| Attribute | Result |
| :--- | :--- |
| **Test case description** | Verify negative numbers and ordinary values are not modified by CSV sanitization. |
| **Expected result** | Negative numeric/text values, normal text, `None`, and positive integers remain unchanged. |
| **Actual result** | Every tested value remained unchanged. |
| **Status** | **PASS** |

## UT-URL-03

| Attribute | Result |
| :--- | :--- |
| **Test case description** | Verify empty and symbol-only slugs fall back to `listing`. |
| **Expected result** | `None`, empty strings, whitespace, symbols, and hyphens produce `listing`. |
| **Actual result** | All tested values returned `listing`. |
| **Status** | **PASS** |

## UT-URL-04

| Attribute | Result |
| :--- | :--- |
| **Test case description** | Verify slug normalization for case, spacing, punctuation, and duplicate separators. |
| **Expected result** | Test inputs normalize to lowercase hyphenated slugs. |
| **Actual result** | `Lakeside Villa`, `Spa & Resort`, spaced slashes, underscores, and edge hyphens normalized to the expected slugs. |
| **Status** | **PASS** |

## UT-URL-05

| Attribute | Result |
| :--- | :--- |
| **Test case description** | Verify Unicode word characters are preserved in generated slugs. |
| **Expected result** | `Kamra Pérola` becomes `kamra-pérola`. |
| **Actual result** | The implementation returned `kamra-pérola`. |
| **Status** | **PASS** |
