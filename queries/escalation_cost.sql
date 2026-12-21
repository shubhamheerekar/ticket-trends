-- How much longer an escalated ticket takes to close. Open tickets are left out.
SELECT CASE escalated WHEN 1 THEN 'escalated' ELSE 'not escalated' END AS route,
       COUNT(*) AS closed_tickets,
       ROUND(AVG((julianday(closed) - julianday(opened)) * 24), 1) AS avg_hours
FROM tickets
WHERE closed IS NOT NULL
GROUP BY escalated
ORDER BY escalated;
