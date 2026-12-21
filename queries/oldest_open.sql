-- Open tickets, oldest first.
SELECT id, customer, topic, opened,
       CAST(julianday(:today) - julianday(opened) AS INTEGER) AS days_open
FROM tickets
WHERE closed IS NULL
ORDER BY opened
LIMIT 5;
