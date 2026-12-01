DROP TABLE IF EXISTS employees;
DROP table if exists departments;

create table departments (
    dpt_id INT,
    dpt_name text
);


CREATE table employees(

    emp_id INT, 
    name text,
    dpt_id INT,
    salary int
);

insert into departments values
    (101, 'IT'), 
    (102, 'HR'),
    (103, 'Marketing');

INSERT into employees VALUES
(1, 'Iqra', 101, 1000000),
(2, 'Aliza', 102, 1000000),
(3, 'Anu', 103, 1000000),
(4, 'Hajo', 102, 1000000),
(5, 'sab', 101, 1000000);

SELECT * FROM employees;


select d.dpt_name, e.name
from departments d
inner join employees e
on d.dpt_id = e.dpt_id;

INSERT INTO employees VALUES(6, 'Zara', 900, 500000);

select * FROM employees;

SELECT d.dpt_name, e.name
from departments d
INNER JOIN employees e
on d.dpt_id = e.dpt_id;