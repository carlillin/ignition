SELECT
	(
	SELECT COUNT(inv.id) 
	FROM excmms_inventory AS inv
		LEFT JOIN excmms_location AS loc
			ON inv.location_id = loc.id
	WHERE loc.component_id = component.id 
		AND inv.used = 0
	) AS total
	, (SELECT COUNT(id) FROM excmms_location WHERE component_id = component.id AND active = 1) AS locations
FROM excmms_component AS component
WHERE component.id = :id