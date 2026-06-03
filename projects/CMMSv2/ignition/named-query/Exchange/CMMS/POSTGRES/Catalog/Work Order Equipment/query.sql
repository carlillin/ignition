SELECT 
	JSON_BUILD_OBJECT('id', equipment.id, 'name', equipment.name)
FROM excmms_equipment AS equipment
WHERE equipment.id IN (SELECT CAST(JSON_ARRAY_ELEMENTS(equipment::json) #>> '{}' AS INTEGER) FROM excmms_work_order WHERE id = :workorder_id)