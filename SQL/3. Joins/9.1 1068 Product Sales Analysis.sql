/*
rgba(255, 255, 255, 0) Product Sales Analysis I** (Easy).
 My summary: two tables, 
 `Sales(sale_id, product_id, year, quantity, price)` and
  `Product(product_id, product_name)`.
   Report the **product_name**, **year** and **price** for each sale in `Sales`.

Example data:
```
Sales:                                        Product:
sale_id | product_id | year | quantity | price     product_id | product_name
1       | 100        | 2008 | 10       | 5000      100         | Nokia
2       | 100        | 2009 | 12       | 5000      200         | Apple
7       | 200        | 2011 | 15       | 9000      300         | Samsung
```

**Predict first:** which rows appear, and which columns? Then write it from blank. Think about which join type fits: does every sale have a product?

*/

SELECT p.product_name, s.year, s.price
from Sales s
inner join Product p
on s.product_id = p.product_id;