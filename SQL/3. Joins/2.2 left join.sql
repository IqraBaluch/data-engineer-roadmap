select e.name, e.dpt_id
from employees e
left join departments d
on e.dpt_id = d.dpt_id