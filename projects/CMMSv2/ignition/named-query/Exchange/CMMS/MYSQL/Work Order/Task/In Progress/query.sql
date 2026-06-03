UPDATE excmms_work_order_task
SET owner = :owner
	, started_at = CURRENT_TIMESTAMP()
	, status_type = 'in-progress'
	, inventory_locks = :inventory_locks
WHERE id = :id