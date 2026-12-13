insert into orders (order_id , customer_id, order_date)
values 
("O001", "C001", "2026-09-01"),
("O002", "C003", "2026-09-03"),
("O003", "C001", "2026-09-05"),
("O004", "C002", "2026-09-07"),
("O005", "C004", "2026-09-10"),
("O006", "C005", "2026-09-12"),
("O007", "C003", "2026-09-15"),
("O008", "C001", "2026-09-18");

INSERT INTO orders
VALUES ("O010", "C999", "2026-09-21");

INSERT INTO order_items (order_id, product_id, quantity)
VALUES
('O001', 'P001', 2),
('O001', 'P003', 1),
('O002', 'P002', 1),
('O002', 'P001', 3),
('O003', 'P004', 1),
('O004', 'P005', 2),
('O005', 'P006', 1),
('O006', 'P007', 1),
('O007', 'P008', 2),
('O008', 'P009', 5);

INSERT INTO payments
(payment_id, order_id, payment_date, payment_method, amount, payment_status)
VALUES
('PAY010', 'O999', '2026-09-21', 'UPI', 1000, 'SUCCESS');

INSERT INTO orders (order_id, customer_id, order_date)
VALUES ('O010', 'C002', '2026-09-22');

INSERT INTO order_items (order_id, product_id, quantity)
VALUES ('O010', 'P001', 2);




