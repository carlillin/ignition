UPDATE excmms_work_order
SET
	name = :name
	, description = :description
	, steps = :steps
	, completion_time = :completion_time
	, schedule_type = :schedule_type
	, schedule = :schedule
	, active = :active
	, equipment = :equipment
WHERE id = :id