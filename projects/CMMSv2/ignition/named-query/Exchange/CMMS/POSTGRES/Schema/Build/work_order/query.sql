CREATE TABLE IF NOT EXISTS excmms_work_order (
	id INT NOT NULL GENERATED ALWAYS AS IDENTITY
	, schedule_type TEXT DEFAULT NULL
	, name TEXT
	, description TEXT
	, steps TEXT
	, equipment TEXT
	, completion_time INT DEFAULT NULL
	, schedule TEXT
	, schedule_id TEXT DEFAULT NULL
	, active INT DEFAULT 1
	, PRIMARY KEY (id)
)