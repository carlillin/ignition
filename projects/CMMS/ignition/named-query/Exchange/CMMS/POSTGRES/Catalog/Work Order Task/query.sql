SELECT
	JSON_BUILD_OBJECT('id', task.id
		, 'name', task.name 
		, 'status', task.status
		, 'owner', task.owner
		, 'timestamp',task.recent_action
		) AS item
FROM 
(
	SELECT 
		task.id
		, CONCAT(workorder.name, ' [', equipment.name, ']') AS name
		, task.status_type AS status
		, COALESCE(task.completed_at, task.started_at, task.issued_at) AS recent_action
		, COALESCE(task.owner, '') AS owner
	FROM excmms_work_order_task AS task
		LEFT JOIN excmms_work_order AS workorder
			ON task.workorder_id = workorder.id
		LEFT JOIN excmms_equipment AS equipment
			ON task.equipment_id = equipment.id
) AS task
WHERE task.name LIKE CONCAT('%', :search, '%')
	AND task.status = :status