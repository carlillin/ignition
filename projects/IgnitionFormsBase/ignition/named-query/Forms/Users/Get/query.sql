SELECT 
	DISTINCT f.createdby AS value,
	f.createdby AS label
FROM 
	forms_forms f
ORDER BY 
	f.createdby ASC