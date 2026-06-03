INSERT INTO excmms_work_order_task (workorder_id, equipment_id, status_type, issued_at, inventory_locks)
VALUES (:workorder_id, :equipment_id, 'issued', CURRENT_TIMESTAMP(), '[]')