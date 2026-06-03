SELECT 
	equipment.id
	, site.name AS site
	, equipment.name
FROM excmms_vendor AS vendor
	LEFT JOIN excmms_equipment AS equipment
		ON vendor.id = equipment.vendor_id
	LEFT JOIN excmms_site AS site
		ON equipment.site_id = site.id
WHERE vendor.id = :id
	AND equipment.active = 1
	AND site.active = 1
ORDER BY site.name ASC
	, equipment.name ASC