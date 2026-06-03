INSERT INTO excmms_equipment (name, site_id, vendor_id, tag_path)
SELECT 
	:name
	, site.id
	, vendor.id
	, :tag_path
FROM excmms_site AS site
	JOIN excmms_vendor AS vendor
WHERE site.name = :site
	AND vendor.name = :vendor