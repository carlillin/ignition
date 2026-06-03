SELECT 
	task.id
	, workorder.name
	, task.owner
FROM excmms_work_order_task AS task
	LEFT JOIN excmms_work_order AS workorder
		ON task.workorder_id = workorder.id
WHERE status_type = 'in-progress'