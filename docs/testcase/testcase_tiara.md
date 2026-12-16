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
| **Actual Result** | System shows a confirmation alert appeared after clicking Settle; bill ' ' did not appear under 'Today', only appearing under 'Last year' with amount ' ' instead of ' ' |
| **Status** | FAIL ('BUG - T - 01) |
|**Timestamp** | |

### TC-BB-T-03 
| Attribute | Description |
|:--- | :--- |
| **Test Case ID** | TC-BB-T-03 |
| **Test Scenario** | Verify Restaurant POS room charge selector excludes vacant/unoccupied rooms |
| **UI Target** | Restaurant POS Screen ('Poolside Bar') - 'Charge to room (optional)' dropdown |
| **Preconditions** | User is logged in and 'Room 104' is available in the room charge selector |
| **Test Steps** | 1. Open **Restaurant POS** page. <br> 2. Click the **Charge to room (optional)** dropdown field on the right panel. <br> 3. Inspect the list of available rooms displayed in the dropdown |
| **Expected Result** | Dropdown only lists occupied rooms and hides vacant rooms . |
| **Actual Result** | Dropdown only displayed occupied rooms and successfully excluded all vacant rooms  |
| **Status** | PASS |
|**Timestamp** | |

### TC-BB-T-04
| Attribute | Description |
|:--- | :--- |
| **Test Case ID** | TC-BB-T-04 |
| **Test Scenario** | Verify role-based access restriction blocks unauthorized users from restricted Finance/Admin pages |
| **UI Target** | Role-based Navigation & Restricted Modul Access ('Reports' / 'Settings' / '/app') |
| **Preconditions** | User is logged in with a non-admin or restricted operational role |
| **Test Steps** | 1. Login using a restricted staff account (or test role switch via profile menu) <br> 2. Attempt to open restricted finance, Night audit, or backend /app pages. <br> 3. Observe the UI response |
| **Expected Result** | System denies access and displays a "Not Permitted" ,message or restricts the menu item|
| **Actual Result** | System blocked access and displayed a **Not Permitted** modal stating: "User gm@kamra.local does not have doctype access via role permission for document Page — No permission for Page" |
| **Status** | PASS |
|**Timestamp** | |

### TC-BB-T-05
| Attribute | Description |
|:--- | :--- |
| **Test Case ID** | TC-BB-T-05 |
| **Test Scenario** | Verify unauntheticated user is redirected to login page when accesing staff dashboard directly |
| **UI Target** | Staff dashboard route protection ('/kamra' / '/kamra/hk'  |
| **Preconditions** | Browser has no active login session (Private/Incognito window) |
| **Test Steps** | 1. Open a new Private/Incognito browser window. <br> 2. Enter `https://demo.kamrapms.com/kamra` directly in the address bar and press enter. <br> 3. Observe whether protected operational data is blocked |
| **Expected Result** | Browser automatically redirects to the login/entry screen and blocks access to internal room or guest records|
| **Actual Result** | Browser automatically redirected to the Kamra PMS sign-in screen, and block access to all internal room and guest records |
| **Status** | PASS |
|**Timestamp** | |
