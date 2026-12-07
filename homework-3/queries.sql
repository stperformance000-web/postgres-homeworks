SELECT c.company_name AS customer, CONCAT(e.first_name, ' ', e.last_name) AS employee
FROM orders o
JOIN customers c USING (customer_id)
JOIN employees e USING (employee_id)
JOIN shippers s ON o.ship_via = s.shipper_id
WHERE c.city = 'London'
  AND e.city = 'London'
  AND s.company_name = 'United Package';

SELECT p.product_name, p.units_in_stock, s.contact_name, s.phone
FROM products p
JOIN suppliers s USING (supplier_id)
JOIN categories c USING (category_id)
WHERE p.discontinued <> 1
  AND p.units_in_stock < 25
  AND c.category_name IN ('Dairy Products', 'Condiments')
ORDER BY p.units_in_stock ASC;

SELECT c.company_name
FROM customers c
LEFT JOIN orders o USING (customer_id)
WHERE o.order_id IS NULL;

SELECT product_name
FROM products
WHERE product_id IN (
    SELECT product_id
    FROM order_details
    WHERE quantity = 10
);
