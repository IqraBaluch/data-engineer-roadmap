/*
LC 183 Customers Who Never Order (Easy)
https://leetcode.com/problems/customers-who-never-order

Tables: Customers(id, name), Orders(id, customerId)
Return the names of customers who never placed an order.

Example (made up):
Customers: 1 Joe, 2 Henry, 3 Sam, 4 Max
Orders:    customerId 3, customerId 1
Result:    Henry, Max

Lesson: LEFT JOIN keeps every customer. A customer with no order
        gets NULL on the Orders side, so filter with IS NULL
        (never = NULL).
*/

select c.name as Customers
from Customers c
left join Orders o
on c.id = o.customerId
where o.customerId IS NULL;
