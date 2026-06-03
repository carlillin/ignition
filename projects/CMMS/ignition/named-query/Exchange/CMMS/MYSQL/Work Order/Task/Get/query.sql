SELECT 
	task.id
	, task.status_type
	, task.issued_at
	, task.owner
	, task.started_at
	, task.workorder_id
	, workorder.name AS workorder
	, task.equipment_id
	, equipment.name AS equipment
	, task.completed_at
	, task.inventory_locks
FROM excmms_work_order_task AS task
	LEFT JOIN excmms_work_order AS workorder
		ON task.workorder_id = workorder.id
	LEFT JOIN excmms_equipment AS equipment
		ON task.equipment_id = equipment.id
WHERE task.id = :id