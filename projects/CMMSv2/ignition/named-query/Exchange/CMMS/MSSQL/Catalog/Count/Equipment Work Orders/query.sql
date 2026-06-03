SELECT COUNT(equipment_id) AS counts
FROM excmms_work_order_task 
WHERE equipment_id = :equipment_id
	AND status_type != 'complete'