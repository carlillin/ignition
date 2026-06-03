INSERT INTO excmms_component (name, vendor_id)
SELECT 
	:name
	, id
FROM excmms_vendor
WHERE name = :vendor