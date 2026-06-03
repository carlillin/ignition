SELECT
	JSON_OBJECT(
		'id', equipment.id
		, 'name', equipment.name
	)
FROM excmms_work_order AS workorder
	LEFT JOIN excmms_equipment AS equipment
		ON (JSON_CONTAINS(CAST(workorder.equipment AS JSON), CAST(equipment.id AS JSON)))
WHERE workorder.id = :workorder_id