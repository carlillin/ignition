UPDATE 
	forms_forms
SET 
	retired = CURRENT_TIMESTAMP,
	retiredby = :retiredBy
WHERE
	id = :id