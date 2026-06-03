SELECT
	JSON_BUILD_OBJECT('id', id, 'name', name, 'active', active, 'is_scheduled', CASE WHEN schedule_id IS NOT NULL THEN 1 ELSE 0 END) AS item
FROM excmms_work_order
WHERE name LIKE CONCAT('%', :search, '%')
	AND active IN (:show, 1)
ORDER BY {sortBy} ASC