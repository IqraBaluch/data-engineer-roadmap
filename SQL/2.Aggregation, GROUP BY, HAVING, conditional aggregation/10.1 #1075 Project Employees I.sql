/*
LeetCode 1075. Project Employees I  (Easy)
Accepted 8 / 8 on 3 Dec, written alone (failed once, then debugged).

Question: (paste the question and the example from LeetCode here)

Idea: join Project to Employee on employee_id, then one row per project
(GROUP BY project_id) with the average experience, rounded to 2 places.
sum(x) / count(x) is the same as avg(x) when there are no NULLs; AVG skips NULLs.
Slips: not sure where SUM and COUNT go; forgot ROUND the first time.
*/
select p.project_id, round(sum(experience_years) / count(project_id), 2) as average_years
from Employee e
inner join Project p
on p.employee_id = e.employee_id
group by p.project_id;
