## Black-Box 

### TC-BB-A2-01

| Attribute | Description |
| :--- | :--- |
| **Test Case ID** | TC-BB-A2-01 |
| **Test Scenario** | Verify walk-in booking and immediate check-in updates room and reservation status to In-House |
| **UI Target** |Front Desk / Walk- in Modal & In House List |
| **Preconditions** | User is logged in as 'Gita Menon' (Front Desk) and Room '105' has status 'CLEAN' (Vacant) |
| **Test Steps** | 1. Open **Today** / **Front Desk** page and click **New booking / Walk-in**.<br>2. Select Room '105' for 1 night ('Dec 16 - Dec 17, 2026'), enter guest name 'El', phone, and ID details.<br>3. Collect payment an click **Collect and continue to check-in**. |
| **Expected Result** | Guest status updates to 'IN-HOUSE' and Room '105' is assigned as occupied on the front Desk list |
| **Actual Result** | System displayed "El is checked in to room 105" and listed guest 'El' under the 'In House' tab (Room 105, Walk-in, Paid) |
| **Status** | PASS|
| **Timestamp** | 16/12/2026 17:44 |
| **Evidence** | 

### TC-BB-A2-02

| Attribute | Description |
| :--- | :--- |
| **Test Case ID** | TC-BB-A2-02 |
| **Test Scenario** | Verify moving an In-House guest to another clean room updates both room statuses |
| **UI Target** | Tape Chart / Room Board / In House List |
| **Preconditions** | User is logged in as 'Gita Menon', Guest 'El' is currently 'IN-HOUSE' in Room '106' is vacant with status 'CLEAN' |
| **Test Steps** | 1. Open the active reservation for Guest 'El' in Room '105'.<br>2. Select **Room Move** and choose target Room '106' ('CLEAN')<br>3. Confirm the room move action an verify the **In House** list. |
| **Expected Result** | Reservation moves to room '106' ('OCCUPIED') and previous Room '105' automatically updates to 'DIRTY' |
| **Actual Result** | Guest 'El' successfully moved from Room '105' to Room '106' under the 'In House' tab ('Dec 16 - Dec 17 . 1 night', Walk-in, Paid |
| **Status** | PASS|
| **Timestamp** | 16/12/2026 18:09 |
| **Evidence** |

### TC-BB-A2-3

| Attribute | Description |
| :--- | :--- |
| **Test Case ID** | TC-BB-A2-03 |
| **Test Scenario** | Verify extending an In-House guest's stay updates check-out ate and reservation duration |
| **UI Target** | In House List / Reservation Detail / Tape Chart |
| **Preconditions** | User is logged in as 'Gita Menon', Guest 'El' is currently 'IN-HOUSE' in Room '106' ('Dec 16 - Dec 17 . 1 night'), and room '106' is available for the next night |
| **Test Steps** | 1. Open the active reservation for Guest 'El' in Room '106'.<br>2. Extend the stay uration by +1 night (changing check-out date from 'Dec 17' to 'Dec 18, 2026')<br>3. Save the updated reservation and verify the **In House** list. |
| **Expected Result** | Check-out date extends by 1 night ('Dec 16 - Dec 18 . 2 night') on the Front Desk schedule |
| **Actual Result** | Guest 'El' stay duration in Room '106' successfully updated to 'Dec 16 - Dec 18 . 2 nights under the 'In House' tab |
| **Status** | PASS|
| **Timestamp** | 16/12/2026 18:32 |
| **Evidence** |

### TC-BB-A2-4

| Attribute | Description |
| :--- | :--- |
| **Test Case ID** | TC-BB-A2-04 |
| **Test Scenario** | Verify system blocks/warns check-in when assigned room has 'DIRTY' status |
| **UI Target** | Front Desk / Check-in Modal (step 3: Room) |
| **Preconditions** | User is logged in as 'Gita Menon', Guest 'Meera Pillai' has a reservation due for check-in today, and assigned Room '205' has status 'DIRTY' |
| **Test Steps** | 1. Open **Today** page and click **Check in** on Guest 'Meera Pillai' under **Arrivals**.<br>2. Proceed to step **3 Room** where Room '205' ('DIRTY') is assigned. <br>3. Observe system validation on the dirty room  assignment. |
| **Expected Result** | System display a warning message that Room '205' is not clean and prevents check-in completion |
| **Actual Result** | System flagged Room '205' with 'Dirty' badge and displayed warning: "This room is not cleaned yet. Pick a clean room, or ask housekeeping first." with a 'Change room or upgrade' prompt |
| **Status** | PASS|
| **Timestamp** | 16/12/2026 18:56 |
| **Evidence** |

### TC-BB-A2-5

| Attribute | Description |
| :--- | :--- |
| **Test Case ID** | TC-BB-A2-05 |
| **Test Scenario** | Verify system prevents check-out when guest folio still has unpaid balance or unsettled bills |
| **UI Target** | Front Desk / Check-out Modal (step 1: Bill) |
| **Preconditions** | User is logged in as 'Gita Menon', Guest 'Sneha Iyer' in Room '102' has an unpaid balance ('₹15,880.00' check-out total and an unposted Laundry bill) |
| **Test Steps** | 1. Go to the **Today** page under **Departures** (or **In House** list) and locate Guest 'Sneha Iyer' (Room '102').<br>2. Click the **Check out** button without settling the unpaid folio balance. |
| **Expected Result** | System blocks immediate check-out, displays an unpaid balance alert/prompt, and keeps guest status as 'IN-HOUSE' |
| **Actual Result** | System opened the Check-out modal, blocked progression by disabling the 'Continue' button, and displayes alerts: "Collect ₹15,880.00 before departure." and "1 bill(s) for this stay are not on the guest's bill yet: Laundry LND-2026-262886 (Ready). Post them to the room or settle them before check-out." |
| **Status** | PASS|
| **Timestamp** | 16/12/2026 18:56 |
| **Evidence** |
