SELECT 
	f.id, 
	f.name,
	p.id parentId,
	p.name parentName
FROM 
	forms_folders f
		LEFT JOIN forms_folders p ON p.id = f.parentid
ORDER BY 
	p.name ASC, f.name ASC