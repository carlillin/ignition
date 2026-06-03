SELECT
	workorder.name
	, task.status_type
	, task.issued_at
	, COALESCE(task.completed_at, task.started_at, task.issued_at) AS last_activity
	, COALESCE(task.owner, 'No Owner') AS owner
FROM excmms_equipment AS equipment
	LEFT JOIN excmms_work_order_task AS task
		ON equipment.id = task.equipment_id
	LEFT JOIN excmms_work_order AS workorder
		ON task.workorder_id = workorder.id
WHERE equipment.id = :id
	AND task.status_type IN {include}