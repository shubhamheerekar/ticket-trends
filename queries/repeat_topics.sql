-- Topics people keep asking about: good candidates for a help article.
SELECT topic,
       COUNT(*) AS tickets,
       COUNT(DISTINCT customer) AS customers,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM tickets), 1) AS pct_of_all
FROM tickets
GROUP BY topic
HAVING COUNT(*) >= 3
ORDER BY tickets DESC, topic;
