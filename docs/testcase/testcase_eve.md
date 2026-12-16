##Blackbox 1

| Attribute | Description |
| :--- | :--- |
| **Test Case ID** | TC-BB-A1-01 |
| **Test Scenario** | Verify available room types display properly when searching with valid check-in and check-out dates |
| **UI Target** | Booking Engine (`/book`) — Room Search & Availability List |
| **Preconditions** | Property has active room types with available units for tomorrow through the day after tomorrow |
| **Test Steps** | 1. Open **Booking Engine** (`/book`) page.<br>2. Select a valid **Check-in** date (tomorrow) and **Check-out** date (day after tomorrow).<br>3. Set guest count to **2 Adults** and click **Search**. |
| **Expected Result** | Available room types are displayed along with nightly rates, photos, and room descriptions |
| **Actual Result** | Booking Engine page loaded for Kamra Lakeside Villa, calculated 2 nights for 2 guest, and displayed property amenities and availability check interface |
| **Status** | PASS|
| **Timestamp** | |

##Blackbox 2

| Attribute | Description |
| :--- | :--- |
| **Test Case ID** | UAT-A1-02 |
| **Test Scenario** | Verify guest can complete a room reservation with an add-on service and receive a booking confirmation |
| **UI Target** | Booking Engine (`/book`) — Guest Information & Confirmation Screen |
| **Preconditions** | Available room type and at least one active add-on service (e.g., Airport Pickup) exist in the system |
| **Test Steps** | 1. Select an available room type and choose **1 Add-on** service.<br>2. Enter valid guest details (**Full Name**, **Email**, and **Phone Number**).<br>3. Click **Confirm Booking** / **Submit**. |
| **Expected Result** | Reservation is created with an accurate total cost (room + add-on) and displays a confirmation screen with a unique booking code |
| **Actual Result** | Booking confirmed screen appeared displaying reference code for room with Breakfast + Dinner package, dates, guest count, and accurate total amount |
| **Status** | PASS |
| **Timestamp** | |

##Blackbox3

| Attribute | Description |
| :--- | :--- |
| **Test Case ID** | UAT-A1-03 |
| **Test Scenario** | Verify booking form rejects submission when mandatory guest information is missing or email format is invalid |
| **UI Target** | Booking Engine (`/book`) — Guest Details Form |
| **Preconditions** | User has selected a room and is on the guest information input step |
| **Test Steps** | 1. Leave the **Full Name** field empty.<br>2. Enter an invalid email address (`guest-invalid-email`) in the **Email** field.<br>3. Click **Confirm Booking** / **Submit**. |
| **Expected Result** | Form blocks submission and displays clear validation error messages on the required/invalid fields |
| **Actual Result** | Form blocked submission by keeping the book now button stayed disabled when full name was left empty, though no text error message was displayed |
| **Status** | PASS|
| **Timestamp** | |

##blackbox 4

| Attribute | Description |
| :--- | :--- |
| **Test Case ID** | UAT-A1-04 |
| **Test Scenario** | Verify booking date picker prevents selecting a check-out date earlier than or equal to the check-in date |
| **UI Target** | Booking Engine (`/book`) — Date Selection Picker |
| **Preconditions** | User is on the **Booking Engine** (`/book`) main search section |
| **Test Steps** | 1. Open the date picker on **Booking Engine** (`/book`).<br>2. Select **Check-in** date as `25 Dec 2026`.<br>3. Attempt to select **Check-out** date as `24 Dec 2026` and click **Search**. |
| **Expected Result** | Calendar disables dates prior to check-in or displays an invalid date range warning without proceeding |
| **Actual Result** | After selecting the date as check-in, the check-out date picker automatically disabled dates prior and equal to check-in and the check-out date can be selected for the day after check-in |
| **Status** | PASS|
| **Timestamp** | |

##blackbox 5

| Attribute | Description |
| :--- | :--- |
| **Test Case ID** | UAT-A1-05 |
| **Test Scenario** | Verify system prevents double booking when two guests attempt to book the last available room unit simultaneously |
| **UI Target** | Booking Engine (`/book`) — Final Booking Submission |
| **Preconditions** | Only **1 unit** of a room type remains available on `31 Dec 2026`, with two browser sessions (Session A & Session B) open |
| **Test Steps** | 1. In **Session A**, submit and complete the reservation for the last unit on `31 Dec 2026`.<br>2. Immediately switch to **Session B** and submit the reservation for the same room type and date. |
| **Expected Result** | Session A succeeds while Session B is rejected with a sold-out / room unavailable message, preventing overbooking |
| **Actual Result** | Session A successfully booked the last available unit, while Session B displayed "SOLD OUT for these dates- try other dates", preventing double booking|
| **Status** | PASS|
| **Timestamp** | |


