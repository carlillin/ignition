SELECT
	JSON_BUILD_OBJECT('value', equipment.id, 'label', CONCAT(site.name, '/', equipment.name), 'isDisabled', equipment.active) AS item
FROM excmms_equipment AS equipment
	LEFT JOIN excmms_site AS site
		ON equipment.site_id = site.id
ORDER BY site.name, equipment.name