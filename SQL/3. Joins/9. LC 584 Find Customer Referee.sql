/*
LC 584 Find Customer Referee (Easy)
Table: Customer(id, name, referee_id)
Return the names of customers who were NOT referred by the customer with id = 2.
Note: referee_id can be NULL.

id | name | referee_id
1  | Will | NULL
2  | Jane | NULL
3  | Alex | 2
4  | Bill | NULL
5  | Zack | 1
6  | Mark | 2
*/

select name 
from Customer
where referee_id <> 2 or referee_id IS NULL;
