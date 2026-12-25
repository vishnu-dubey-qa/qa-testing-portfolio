-- =====================================================================
-- QA Database Validation Practice Queries (Hypothetical Schema)
-- Author: Vishnu Dubey
-- Scope: SELECT, WHERE, GROUP BY for common QA data verification tasks
--
-- Hypothetical Tables Used:
--   users  (user_id, full_name, email, status, created_at)
--   orders (order_id, user_id, payment_method, total_amount, order_status, created_at)
-- =====================================================================

-- 1. Verify a newly registered user record exists in the database
SELECT user_id, full_name, email, status
FROM users
WHERE email = 'testuser@example.com';

-- 2. Verify order details after a POS or checkout transaction
SELECT order_id, user_id, payment_method, total_amount, order_status
FROM orders
WHERE order_id = 10045;

-- 3. Check for failed or pending card payments
SELECT order_id, user_id, total_amount, order_status
FROM orders
WHERE payment_method = 'Card'
  AND order_status IN ('Failed', 'Pending');

-- 4. Detect duplicate user emails (data integrity check)
SELECT email, COUNT(*) AS email_count
FROM users
GROUP BY email
HAVING COUNT(*) > 1;

-- 5. Count total orders by payment method (reconciliation check)
SELECT payment_method, COUNT(*) AS total_orders
FROM orders
GROUP BY payment_method;

-- 6. Check for orders with missing or invalid (zero/negative) amounts
SELECT order_id, user_id, total_amount, order_status
FROM orders
WHERE total_amount IS NULL
   OR total_amount <= 0;
