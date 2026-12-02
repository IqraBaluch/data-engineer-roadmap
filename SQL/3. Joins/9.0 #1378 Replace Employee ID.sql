/*
rgba(0, 0, 0, 0.53) Replace Employee ID With The Unique Identifier (Easy). 

Two tables:

Employees(id, name)
EmployeeUNI(id, unique_id)

Question: show the unique_id of each employee, together with the employee's name. An employee with no unique ID must still appear, with NULL as the unique_id.

Example data:

Employees:            EmployeeUNI:
id  | name            id | unique_id
1   | Alice           3  | 1
7   | Bob             11 | 2
11  | Meir            90 | 3
90  | Winston
3   | Jonathan

*/

SELECT u.unique_id, e.name
from Employees e
left join EmployeeUNI u
on e.id = u.id;

