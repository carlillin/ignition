INSERT INTO excmms_work_order_task (workorder_id, equipment_id, status_type, issued_at, inventory_locks)
SELECT 
	id AS workorder_id
	, CAST(JSON_ARRAY_ELEMENTS(equipment::json) #>> '{}' AS INTEGER) AS equipment_id
	, 'issued' AS status_type
	, NOW() AS issued_at
	, '[]' AS inventory_locks
FROM excmms_work_order
WHERE id = :workorder_id