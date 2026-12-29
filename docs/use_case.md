# Use Case: Place and Process Order

Actor: Student and Canteen Staff
Goal: Place an order and process it in FIFO order.

## Main Flow
1. Student selects an item from the menu.
2. Student enters quantity and places the order.
3. System calculates the bill.
4. System adds the order to the pending queue.
5. Canteen staff views the pending queue.
6. Staff processes the next order in FIFO order.
7. System marks the order as processed and shows the bill.

## In Scope
- View menu
- Place order
- Cancel eligible order
- View pending queue
- Process next order
- Calculate bill

## Out of Scope
- Online payment
- Home delivery
- Multiple canteens