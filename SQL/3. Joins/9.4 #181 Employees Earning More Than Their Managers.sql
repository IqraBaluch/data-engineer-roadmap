/*
LC 181 Employees Earning More Than Their Managers (Easy)
https://leetcode.com/problems/employees-earning-more-than-their-managers

Table: Employee(id, name, salary, managerId)
Return the employees who earn more than their manager.

id | name  | salary | managerId
1  | Joe   | 70000  | 3
2  | Henry | 80000  | 4
3  | Sam   | 60000  | NULL
4  | Max   | 90000  | NULL
Result: Joe

Lesson: a self join. The same table is used twice:
        e = the employee, m = the manager.
        The copy that owns managerId is the employee,
        and e.managerId points to m.id.
*/

select e.name as Employee
from Employee e
join Employee m
on e.managerId = m.id
and e.salary > m.salary;
