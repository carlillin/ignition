INSERT INTO excmms_work_order (name, description, steps, schedule_type, schedule, completion_time, equipment)
SELECT
	:name
	, 'Test Kit Work Order'
	, '[]'
	, 'no-schedule'
	, ''
	, NULL
	, :equipment