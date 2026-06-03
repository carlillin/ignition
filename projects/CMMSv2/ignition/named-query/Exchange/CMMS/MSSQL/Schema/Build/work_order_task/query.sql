CREATE TABLE excmms_work_order_task (
	id INT NOT NULL IDENTITY
	, workorder_id INT NOT NULL
	, equipment_id INT NOT NULL
	, status_type VARCHAR(MAX) DEFAULT NULL
	, issued_at DATETIME2(0) DEFAULT NULL
	, started_at DATETIME2(0) DEFAULT NULL
	, completed_at DATETIME2(0) DEFAULT NULL
	, owner VARCHAR(MAX)
	, inventory_locks VARCHAR(MAX)
	, PRIMARY KEY (id)
	, FOREIGN KEY (workorder_id) REFERENCES excmms_work_order(id)
	, FOREIGN KEY (equipment_id) REFERENCES excmms_equipment(id)
)