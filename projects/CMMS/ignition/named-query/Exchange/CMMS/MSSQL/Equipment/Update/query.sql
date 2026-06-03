UPDATE excmms_equipment
SET
	name = :name
	, site_id = :site_id
	, vendor_id = :vendor_id
	, tag_path = :tag_path
	, active = :active
WHERE id = :id