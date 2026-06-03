(SELECT 
	f.id,
	f.uuid,
	f.name,
	f.description,
	f.revision,
	f.created,
	f.createdby,
	'dynamic_form' AS type
FROM 
	forms_forms f
WHERE 
	((:folderId IS NULL AND f.folderid IS NULL) OR (:folderId IS NOT NULL AND f.folderid = :folderId)) AND 
	{search} AND 
	{userSearch} AND 
	{dateSearch} AND 
	{retiredSearch})
	
UNION 

(SELECT 
	f.id,
	NULL uuid,
	f.name,
	NULL AS description,
	NULL AS revision,
	NULL AS created,
	NULL AS createdby,
	'folder' AS type
FROM 
	forms_folders f
WHERE 
	((:folderId IS NULL AND f.parentid IS NULL) OR (:folderId IS NOT NULL AND f.parentId = :folderId)) AND 
	{folderSearch})
	
ORDER BY 
	type DESC, name ASC
	