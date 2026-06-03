SELECT 
	f.id
FROM 
	forms_forms f
WHERE 
	((:folderId IS NULL AND f.folderid IS NULL) OR (:folderId IS NOT NULL AND f.folderid = :folderId)) AND 
	f.name = :name AND f.retired IS NULL AND f.revision = :revision