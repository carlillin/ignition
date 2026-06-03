INSERT INTO excmms_work_order_task (workorder_id, equipment_id, status_type, issued_at, inventory_locks)
SELECT 
	id AS workorder_id
	, equipment_ids.*
	, 'issued' AS status_type
	, CURRENT_TIMESTAMP() AS issued_at
	, '[]' AS inventory_locks
FROM excmms_work_order
	, JSON_TABLE(
		JSON_EXTRACT(equipment, "$[*]")
		, "$[*]" COLUMNS (equipment_id INT PATH "$")
	) AS equipment_ids
WHERE id = :workorder_id