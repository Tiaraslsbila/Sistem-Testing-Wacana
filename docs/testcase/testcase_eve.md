## UAT-A1-01

| Attribute | Description |
| :--- | :---|
| **Test Case ID** | UAT-A1-01|
| **Test Scenario** | Verify guest can search available rooms on the booking engine with valid check-in, check-out dates, and guest count |
| **UI Target** | Booking Engine ('/book') - Room Availability Search |
| **Preconditions** | Property has active room types with available units for the selected dates |
| **Test Steps** | 1. Open **Booking Engine ('/book') page.<br>2. Select valid **Check-in** and **Check-out** dates.<br>3. Set guest count to **2 Adults** and click **Search**. |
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
