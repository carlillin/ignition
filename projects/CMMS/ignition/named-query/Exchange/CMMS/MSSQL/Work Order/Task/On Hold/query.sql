UPDATE excmms_work_order_task
SET status_type = 'on-hold'
	, inventory_locks = '[]'
WHERE id = :id