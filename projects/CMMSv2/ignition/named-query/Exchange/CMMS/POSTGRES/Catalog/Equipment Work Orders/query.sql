SELECT
	JSON_BUILD_OBJECT(
		'name', workorder.name
		, 'status', task.status_type
		, 'issued_at' , task.issued_at
		, 'owner', task.owner
	)
FROM excmms_equipment AS equipment
	LEFT JOIN excmms_work_order_task AS task
		ON equipment.id = task.equipment_id
	LEFT JOIN excmms_work_order AS workorder
		ON task.workorder_id = workorder.id
WHERE equipment.id = :id
	AND task.status_type IN {include}
ORDER BY task.issued_at ASC