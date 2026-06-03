WITH inventory_counts AS (
	SELECT
		inv.id
		, inv.name
		, inv.min_quantity
		, inv.max_quantity
		, inv.inventory
		, CAST(100*COALESCE(NULLIF((inv.inventory - inv.min_quantity), 0), inventory)/
			COALESCE(NULLIF((inv.max_quantity - inv.min_quantity), 0), inventory) AS REAL) AS state
	FROM (
	
		SELECT 
			location.id
			, location.name
			, location.min_quantity
			, location.max_quantity
			, (SELECT COUNT(id) FROM excmms_inventory WHERE location_id = location.id AND used != 1) AS inventory
		FROM excmms_location AS location
	) AS inv
)

SELECT 
	id
	, name
FROM inventory_counts
WHERE (inventory = 0 OR state < 50)
ORDER BY state ASC