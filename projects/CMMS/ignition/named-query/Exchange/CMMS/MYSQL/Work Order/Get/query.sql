SELECT
	id
	, schedule_type
	, name
	, description
	, steps
	, schedule
	, schedule_id
	, equipment
	, completion_time
	, active
FROM excmms_work_order
WHERE id = :id