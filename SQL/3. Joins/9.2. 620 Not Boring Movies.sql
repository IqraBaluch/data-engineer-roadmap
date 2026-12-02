/*
LC 620 Not Boring Movies (Easy)
https://leetcode.com/problems/not-boring-movies

<< paste the question text and the example tables from LeetCode here >>

Lesson: "not equal to one value" is <> (IS NOT is only for NULL);
        odd id is id % 2 = 1.
*/

-- 1. Your version
select id, movie, description, rating
from cinema
where (id % 2 != 0) and description NOT IN ('boring')
order by rating desc;

-- 2. <> for "not equal", and = 1 for odd
select id, movie, description, rating
from cinema
where id % 2 = 1 and description <> 'boring'
order by rating desc;

-- 3. != for "not equal"
select id, movie, description, rating
from cinema
where id % 2 = 1 and description != 'boring'
order by rating desc;

-- 4. NOT (...) around an equals
select id, movie, description, rating
from cinema
where id % 2 = 1 and NOT (description = 'boring')
order by rating desc;

-- 5. MOD() function instead of the % sign
select id, movie, description, rating
from cinema
where MOD(id, 2) = 1 and description <> 'boring'
order by rating desc;