SELECT
	JSON_BUILD_OBJECT('id', id, 'identifier', identifier, 'active', active, 'entered_time', entered_time) AS item
FROM excmms_inventory
WHERE location_id = :location_id
	AND identifier LIKE CONCAT('%', :search, '%')
	AND active IN (:show, 1)
	AND used = 0