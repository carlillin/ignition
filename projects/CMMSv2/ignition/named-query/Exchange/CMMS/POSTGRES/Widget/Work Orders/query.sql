SELECT 
	SUM(tbl.issued) AS issued
	, SUM(tbl.in_progress) AS in_progress
	, SUM(tbl.on_hold) AS on_hold
FROM
(
	SELECT 
		SUM(CASE WHEN status_type = 'issued' THEN 1 ELSE 0 END) AS issued
		, SUM(CASE WHEN status_type = 'in-progress' THEN 1 ELSE 0 END) AS in_progress
		, SUM(CASE WHEN status_type = 'on-hold' THEN 1 ELSE 0 END) AS on_hold
	FROM excmms_work_order_task
	WHERE status_type != 'complete'
	GROUP BY status_type
) AS tbl