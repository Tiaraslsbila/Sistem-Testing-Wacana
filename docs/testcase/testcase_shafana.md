### TC-BB-A3-01
| Attribute | Description |
|:--- | :---- |
| **Test Case ID** | TC-BB-A3-01. |
| **Test Scenario** | Verify adding an extra charge item to Folio & Billing updates the Guest folio list and total balance. |
| **UI Target** | Room Board - Folio & Billing. |
| **Preconditions** | User is logged in as Front Desk, Room '201' has status 'OCCUPIED' with an active guest ('Nair') and initial Guest folio balance of 0.00. |
| **Test Steps** | 1. Open **Room Board** page. <br> 2. Click on Room '201' card with 'OCCUPIED' status and active guest ('Nair'). <br> 3. Go to Folio & Billing tab. <br> 4. Under Post a charge, select Type 'Laundry', enter 'Wash & Rinse Clot' in What for form, enter 10000 in Amount (before tax), and submit Post charge by click the Post charge. |
| **Expected Result** | 'Wash & Rinse Cloth' item appears under recent lines in Room '201'; Folio & Billing, and total balances in Guest folio from 0.00 to 10,000.00. |
| **Actual Result** | 'Wash & Rinse Cloth' item successfully appears in recent lines and total balance updates from 0.00 to 10,000.00 in Guest folio. |
| **Status** | PASS. |
| **Timestamp** | 16/12/26 18:51. |

<br>

### TC-BB-A3-02
| Attribute | Description |
|:--- | :---- |
| **Test Case ID** | TC-BB-A3-02. |
| **Test Scenario** | Verify split billing separates corporate folio from Guest folio on an occupied room. |
| **UI Target** | Room Board - Folio & Billing. |
| **Preconditions** | User is logged in as Front Desk, Room '201' has status 'OCCUPIED' with an active guest ('Nair'), has both room charges and minibar / incidental charges (1,00,731.60), and a Corporate account is linked. |
| **Test Steps** | 1. Open **Room Board** page. <br> 2. Click on Room '201' card with 'OCCUPIED' status and active guest ('Nair'). <br> 3. Go to Folio & Billing tab. <br> 4. Click Open full folio. <br> 5. Create/assign a Company folio by click Split folio alongside existing Guest folio, and save. |
| **Expected Result** | Two separate folios ('Guest folio' and 'Company folio') appear under the Folios section for Room '201' with individual balances. |
| **Actual Result** | 'Company folio' is successfully created alongside 'Guest folio' under folios on Room '201'. |
| **Status** | PASS. |
| **Timestamp** | 16/12/26 19:41. |

<br>

### TC-BB-A3-03
| Attribute | Description |
|:--- | :---- |
| **Test Case ID** | TC-BB-A3-03. |
| **Test Scenario** | Verify full payment collection settles the folio balance to zero and allows successful guest Check out. |
| **UI Target** | Room Board - Folio & Billing (Checked Out) |
| **Preconditions** | User is logged in as Front Desk, Room '201' has status 'OCCUPIED' with an active guest ('Nair'), and an unpaid balanace (15,880.00). |
| **Test Steps** | 1. Open **Room Board** page. <br> 2. Click on Room '201' card with 'OCCUPIED' status and active guest ('Nair'). <br> 3. Go to Folio & Billing tab and scroll down to Take a payment form. <br> 4. Select a payment mode in How (e.g, 'Cash'), enter exact remaining balance 15,880.00, and submit payment by click Report payment. <br> 5. Go to Now tab and click Check out. <br> 6. Finalize the Check out process. |
| **Expected Result** | Pending laundry bill is posted to folio, full balance it settled to 0.00 (Paid), confirmation message 'Priya Nair is checked out.' is displayed, and Room '201' transition from 'OCCUPIED' to 'VACANT / DIRTY'. |
| **Actual Result** | Pending laundry bill is posted, full payment is settled (balance 0.00), and Check out succeeds with confirmation message 'Priya Nair is checked out', generated invoice, and Room '201' updates to 'DIRTY'. |
| **Status** | PASS. |
| **Timestamp** | 16/12/26 20:09. |

<br>

### TC-BB-A3-04
| Attribute | Description |
|:--- | :---- |
| **Test Case ID** | TC-BB-A3-04. |
| **Test Scenario** | Verify system rejects zero or negative payment amounts on the Guest folio payment form. |
| **UI Target** | Room Board - Folio & Billing (Take a Payment). |
| **Preconditions** | User is logged in as Front Desk, Room '104' has status 'OCCUPIED' with an active guest ('Sharma') and an outstanding Guest folio balance of 20.000,00. |
| **Test Steps** | 1. Open **Room Board** page. <br> 2. Click on Room '104' card with 'OCCUPIED' status and active guest ('Sharma'). <br> 3. Go to Folio & Billing tab and scroll down to Take a payment form. <br> 4. Submit payment by select payment mode in How 'Bank Transfer' and enter -5000 into the Amount field. <br> 5. Attempt to click the Record payment button or enter. |
| **Expected Result** | System blocks the transaction (disables submission or display a validation error indicating the payment amount must be greater than zero) and leaves the Guest folio balance unchanged. |
| **Actual Result** | The Record payment button automatically becomes disabled / unclickable when -5000 is entered in the Amount field and leaving Room '104' Guest folio balance unchanged (2.550,00). |
| **Status** | PASS. |
| **Timestamp** | 16/12/26 23:30. |

<br>

### TC-BB-A3-05
| Attribute | Description |
|:--- | :---- |
| **Test Case ID** | TC-BB-A3-05. |
| **Test Scenario** | Verify daily Night Audit execution closes the operational day and generates a downloadable CSV Report. |
| **UI Target** | Nigh Audit |
| **Preconditions** | User is logged in as Accountant / General Manager with 'kamra Beach Homestay' Operational status 'Ready' for business date. |
| **Test Steps** | 1. Open **Night Audit** page. <br> 2. Click Close the day on 'Kamra Beach Homestay'. <br> 3. Review the pre-close checklist (11 of 12 checks clear) and click Close 16 Dec 2026. <br> 4. Click Export CSV on the completed Night audit report section. |
| **Expected Result** | Daily audit charges / no-shows are posted, the property's business date advances to 17 Dec 2026, status updates to 'Closed' / 'Completed', and a valid CSV audit report file is downloaded. |
| **Actual Result** | Night audit completes with status 'Closed' and 'Completed', posts 2.700,00 (1 no-shows) advanced business date to 17 Dec 2026, and provides downloadable Export CSV report. |
| **Status** | PASS. |
| **Timestamp** | 16/12/26 23:53. |
