SELECT 
	JSON_OBJECT('id': equipment.id, 'name': equipment.name)
FROM excmms_equipment AS equipment
WHERE equipment.id IN (SELECT value FROM OPENJSON((SELECT equipment FROM excmms_work_order WHERE id = :workorder_id)))
