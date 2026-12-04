select d.product_name , s.year , s.price from Sales as s join
Product as d on s.product_id=d.product_id