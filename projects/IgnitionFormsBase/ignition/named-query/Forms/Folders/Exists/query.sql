SELECT 
	COUNT(*)
FROM 
	forms_folders f
WHERE 
	((:parentId IS NULL AND f.parentid IS NULL) OR (:parentId IS NOT NULL AND f.parentid = :parentId)) AND 
	f.name = :name