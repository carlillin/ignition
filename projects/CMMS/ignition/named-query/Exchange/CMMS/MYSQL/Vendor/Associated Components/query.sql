SELECT 
	component.id
	, component.name
FROM excmms_vendor AS vendor
	LEFT JOIN excmms_component AS component 
		ON vendor.id = component.vendor_id
WHERE vendor.id = :id
	AND component.active = 1