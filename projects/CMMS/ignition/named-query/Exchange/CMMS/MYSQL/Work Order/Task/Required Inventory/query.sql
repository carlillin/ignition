SELECT workorder.steps
FROM excmms_work_order AS workorder
	LEFT JOIN excmms_work_order_task AS task
		ON workorder.id = task.workorder_id
WHERE task.id = :id