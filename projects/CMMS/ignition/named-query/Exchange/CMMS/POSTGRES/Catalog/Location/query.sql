SELECT 
	JSON_BUILD_OBJECT('id', catalog.id, 'name', catalog.name, 'active', catalog.active, 'count', catalog.cnt
		, 'state', CAST(100*COALESCE(NULLIF(catalog.cnt - catalog.min_quantity, 0), catalog.cnt)/
			COALESCE(NULLIF(catalog.max_quantity - catalog.min_quantity, 0), catalog.cnt) AS REAL)
		) AS item
FROM 
(
	SELECT 
		location.id
		, location.name
		, location.active
		, (SELECT COUNT(id) FROM excmms_inventory WHERE location_id = location.id AND used != 1) AS cnt
		, location.min_quantity
		, location.max_quantity
	FROM excmms_location AS location
	WHERE name LIKE CONCAT('%', :search, '%')
		AND active IN (:show, 1)
		AND {component}
		
	ORDER BY {sortBy} ASC
) AS catalog
WHERE {quantity}