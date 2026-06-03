INSERT INTO excmms_equipment (name, site_id, vendor_id, tag_path)
SELECT 
	:name
	, site.id
	, (SELECT id FROM excmms_vendor WHERE name = :vendor) 
	, :tag_path
FROM excmms_site AS site
WHERE site.name = :site