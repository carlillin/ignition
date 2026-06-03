SELECT 
	JSON_OBJECT('id', site.id, 'label', site.name, 'action', 'view', 'item', 'site'
			, 'items', JSON_ARRAYAGG(
				JSON_OBJECT('id', equipment.id, 'label', equipment.name, 'parent_id', equipment.site_id, 'action', 'view', 'item', 'equipment')
			)
	) AS tree
FROM excmms_site AS site
	LEFT JOIN excmms_equipment AS equipment
		ON site.id = equipment.site_id
			AND equipment.active = 1
WHERE site.active = 1
GROUP BY site.id
ORDER BY site.name