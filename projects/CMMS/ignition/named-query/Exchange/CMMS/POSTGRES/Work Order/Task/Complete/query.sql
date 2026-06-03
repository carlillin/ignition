UPDATE excmms_work_order_task
SET 
	completed_at = NOW()
	, status_type = 'complete'
	, inventory_locks = '[]'
WHERE id = :id