CREATE TABLE IF NOT EXISTS excmms_work_order_task (
	id INT NOT NULL GENERATED ALWAYS AS IDENTITY
	, workorder_id INT NOT NULL
	, equipment_id INT NOT NULL
	, status_type TEXT DEFAULT NULL
	, issued_at TIMESTAMP(0) DEFAULT NULL
	, started_at TIMESTAMP(0) DEFAULT NULL
	, completed_at TIMESTAMP(0) DEFAULT NULL
	, owner TEXT
	, inventory_locks TEXT
	, PRIMARY KEY (id)
	, FOREIGN KEY (workorder_id) REFERENCES excmms_work_order(id)
	, FOREIGN KEY (equipment_id) REFERENCES excmms_equipment(id)
)