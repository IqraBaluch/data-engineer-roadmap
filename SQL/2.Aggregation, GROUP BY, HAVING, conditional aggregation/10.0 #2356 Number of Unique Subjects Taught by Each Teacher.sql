/*
LeetCode 2356. Number of Unique Subjects Taught by Each Teacher  (Easy)
Accepted 14 / 14 on 3 Dec, written alone (it gave an error once, then she fixed it).

Question: (paste the question and the example from LeetCode here)

Idea: one row per teacher (GROUP BY teacher_id); COUNT(DISTINCT subject_id)
counts each subject once, even if the teacher teaches it in several departments.
*/
select teacher_id, count(distinct subject_id) as cnt
from Teacher
group by teacher_id;
