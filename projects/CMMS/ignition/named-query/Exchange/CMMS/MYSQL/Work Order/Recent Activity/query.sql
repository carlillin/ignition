SELECT 
	task.status_type
	, task.issued_at
	, task.owner
FROM excmms_work_order_task AS task
WHERE task.workorder_id = :id
ORDER BY task.issued_at DESC
LIMIT 100