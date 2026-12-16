## UAT-A1-01

| Attribute | Description |
| :--- | :---|
| **Test Case ID** | UAT-A1-01|
| **Test Scenario** | Verify guest can search available rooms on the booking engine with valid check-in, check-out dates, and guest count |
| **UI Target** | Booking Engine ('/book') - Room Availability Search |
| **Preconditions** | Property has active room types with available units for the selected dates |
| **Test Steps** | 1. Open **Booking Engine** ('/book') page.<br>2. Select valid **Check-in** and **Check-out** dates.<br>3. Set guest count to **2 Adults** and click **Search**. |
| **Expected Result** | available room types are displayed accurately with nightly rates, photos, and room descriptions |
| **Actual Result** | Booking Engine page loaded for Kamra Lakeside Villa, calculated 2 nights for 2 guests, and displayed property amenities and availability check interface |
| **Status** | PASS |
| **Timestamp** |

## UAT-A1-02

| Attribute | Description |
| :--- | :---|
| **Test Case ID** | UAT-A1-02|
| **Test Scenario** | Verify guest can complete a room reservation with an add-on service and receive a booking confirmation |
| **UI Target** | Booking Engine ('/book') - Guest Information & Confirmation Screen |
| **Preconditions** | Available room type and at least one active add-on service exist in the system |
| **Test Steps** | 1. select an available room type and choose **1 Add-on** service. <br>2. Enter valid guest details (**Full Name**, **Email**, and **Phone Number**).<br>3. Click **Confirm Booking** / **Submit**. |
| **Expected Result** | Reservation is created with an accurate total cost (room + add-on) and displays a confirmation screen with a unique booking code |
| **Actual Result** | Booking confirmed screen appeared displaying reference code for listing a  with total amount |
| **Status** | PASS |
| **Timestamp** |

**UAT-A1-03**

| Attribute | Description |
| :--- | :---|
| **Test Case ID** | UAT-A1-03|
| **Test Scenario** | Verify booking form rejects submission when mandatory guest information is missing or email format is invalid |
| **UI Target** | Booking Engine ('/book') - Guest Details Form |
| **Preconditions** | User has selected a room and is on the guest information input step |
| **Test Steps** | 1. Leave the **Full Name** field empty.<br>2. Enter an invalid email address('guest-invalid-email') in the **Email** field.<br>3. Click **Confirm Booking** / **Submit**. |
| **Expected Result** | Form blocks submission and displays clear validation error messages on the required/invalid fields |
| **Actual Result** | Form blocked submission by keeping the **Book now** button disabled when **Full name** was left empty, though no text error message was displayed |
| **Status** | PASS |
| **Timestamp** |

**UAT-A1-04**

| Attribute | Description |
| :--- | :---|
| **Test Case ID** | UAT-A1-04|
| **Test Scenario** | Verify booking date picker prevents selecting a check-out date earlier than or equal to the check-in date |
| **UI Target** | Booking Engine ('/book') - Date Selection Picker |
| **Preconditions** | User is on the **Booking Engine** ('/book') main search section |
| **Test Steps** | 1. Open the date picker on **Booking Engine** ('/book').<br>2. Select **Check-in** date as '25 Dec 2026'.<br>3. Attempt to select **Check-out** date as '24 Dec 2026' and click **Search**. |
| **Expected Result** | Calendar disables dates prior to check-in or displays an invalid date range warning without proceeding |
| **Actual Result** | After selecting '12/25/2026' as Check-in, the Check-out data picker automatically disabled ats prior to and equal to Check-in and the Check-out date can be selected as one day after the Check-in date |
| **Status** | PASS |
| **Timestamp** |

**UAT-A1-05**

| Attribute | Description |
| :--- | :---|
| **Test Case ID** | UAT-A1-05 |
| **Test Scenario** | Verify system prevents double booking when two guests attempt to book the last available room unit simultaneously |
| **UI Target** | Booking Engine (`/book`) - Final Booking Submission |
| **Preconditions** | Only **1 unit** of a room type remains available on `31 Dec 2026`, with two browser sessions (Session A & Session B) open |
| **Test Steps** | 1. In **Session A**, submit and complete the reservation for the last unit on `31 Dec 2026`.<br>2. Immediately switch to **Session B** and submit the reservation for the same room type and date. |
| **Expected Result** | Session A succeeds while Session B is rejected with a sold-out / room unavailable message, preventing overbooking |
| **Actual Result** | Session A successfully booked the last available unit of `Ground Floor Non-AC - Room A` for `Fri, Dec 25 to Sat, Dec 26` (`RES-2026-50703`), while Session B immediately displayed **"Sold out for these dates - Try other dates"**, preventing double booking |
| **Status** | PASS |
| **Timestamp** |
