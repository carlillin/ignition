UPDATE excmms_inventory
SET 
	used = 1
	, active = 0
WHERE id IN {ids}