### TC-BB-T-01 
| Attribute | Description |
|:--- | :--- |
| **Test Case ID** | TC-BB-T-01 |
| **Test Scenario** | Verify room status updates from Dirty to Clean on Housekeeping Board |
| **UI Target** | Housekeeping Board |
| **Preconditions** | User is logged in 'Gita Menon' and Room '102' has status 'DIRTY'|
| **Test Steps** | 1. Open **Housekeeping Board** page. <br> 2. Tap on Room '102' with 'DIRTY' status. <br> 3. Select status 'CLEAN' to update |
| **Expected Result** | Room '102' card updates to 'CLEAN' and 'Clean' counter increases by 1 |
| **Actual Result** | Room card status successfully updated from 'DIRTY' to 'CLEAN' on the Housekeeping Board |
| **Status** | PASS |
|**Timestamp** | |

<br>

### TC-BB-T-02 
| Attribute | Description |
|:--- | :--- |
| **Test Case ID** | TC-BB-T-02 |
| **Test Scenario** | Verify Restaurant POS order is successfully posted to guest room folio |
| **UI Target** | Restaurant POS Screen and Order History |
| **Preconditions** | User is logged in and 'Room 104' is available in the room charge selector |
| **Test Steps** | 1. Open **Restaurant POS** page. <br> 2. Add 'Cold Coffee' to the order. <br> 3. Select 'Room 104' in charge to room, click 'Settle', and choose 'Deliver and post to Room 104. <br> 4. Open **Order History** to verify the posted bill |
| **Expected Result** | POS order ' ' is confirmed, shows status 'Posted to room' for 'Room 104', and appears under 'Today' in Order History. |
| **Actual Result** | Room card status successfully updated from 'DIRTY' to 'CLEAN' on the Housekeeping Board |
| **Status** | PASS |
|**Timestamp** | |
