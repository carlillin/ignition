SELECT 
	f.id,
	f.uuid,
	f.name,
	f.revision,
	f.folderid 
FROM 
	forms_forms f 
WHERE 
	f.retired IS NULL 
ORDER BY 
	f.name ASC