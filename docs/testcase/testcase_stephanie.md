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

