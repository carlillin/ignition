SELECT
	(SELECT COUNT(id) FROM excmms_component WHERE vendor_id = vendor.id AND active = 1) AS components
	, (SELECT COUNT(id) FROM excmms_equipment WHERE vendor_id = vendor.id AND active = 1) AS equipment
FROM excmms_vendor AS vendor
WHERE vendor.id = :id