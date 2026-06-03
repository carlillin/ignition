SELECT 
	task.status_type
FROM excmms_work_order_task AS task
WHERE task.id = :id