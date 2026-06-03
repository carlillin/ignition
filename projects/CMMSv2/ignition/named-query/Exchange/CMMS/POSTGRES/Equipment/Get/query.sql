SELECT
	id
	, name
	, site_id
	, vendor_id
	, tag_path
	, active
FROM excmms_equipment
WHERE id = :id