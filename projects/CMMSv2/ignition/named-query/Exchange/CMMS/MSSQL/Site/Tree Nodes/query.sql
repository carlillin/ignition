SELECT 
	JSON_OBJECT('id': site.id, 'label': site.name, 'action': 'view', 'item': 'site'
			, 'items': (
				SELECT 
					id
					, name AS label
					, site_id AS parent_id
					, 'view' AS action
					, 'equipment' AS item
				FROM excmms_equipment
				WHERE site_id = site.id
					AND active = 1
				FOR JSON PATH
				)
	) AS tree
FROM excmms_site AS site
WHERE site.active = 1
ORDER BY site.name