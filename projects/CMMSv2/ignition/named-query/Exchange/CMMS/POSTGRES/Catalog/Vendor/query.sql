SELECT
	JSON_BUILD_OBJECT('id', id, 'name', name, 'active', active) AS item
FROM excmms_vendor
WHERE name LIKE CONCAT('%', :search, '%')
	AND active IN (:show, 1)
ORDER BY {sortBy} ASC