INSERT INTO excmms_work_order_task (workorder_id, equipment_id, status_type, issued_at, inventory_locks)
SELECT 
	workorder.id AS workorder_id
	, equipment.equipment_id
	, 'issued' AS status_type
	, CURRENT_TIMESTAMP AS issued_at
	, '[]' AS inventory_locks
FROM
	(
		SELECT 
			:workorder_id AS _id
			, value AS equipment_id
		FROM OPENJSON((SELECT equipment FROM excmms_work_order WHERE id = :workorder_id))
	) AS equipment
	LEFT JOIN excmms_work_order AS workorder
		ON equipment._id = workorder.id