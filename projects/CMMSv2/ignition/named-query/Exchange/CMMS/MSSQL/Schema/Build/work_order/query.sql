CREATE TABLE excmms_work_order (
	id INT NOT NULL IDENTITY
	, schedule_type TEXT DEFAULT NULL
	, name VARCHAR(MAX)
	, description VARCHAR(MAX)
	, steps VARCHAR(MAX)
	, equipment VARCHAR(MAX)
	, completion_time INT DEFAULT NULL
	, schedule VARCHAR(MAX)
	, schedule_id VARCHAR(MAX) DEFAULT NULL
	, active INT DEFAULT 1
	, PRIMARY KEY (id)
)