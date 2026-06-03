SELECT 
	f.id,
	f.uuid,
	f.name,
	f.description,
	f.revision,
	f.created,
	f.createdby,
	f.retired,
	f.retiredby,
	r.id responseid,
	r.startedby
FROM 
	forms_forms f 
		LEFT JOIN forms_form_responses r ON r.id = :responseId AND r.form_id = f.id AND r.submitted IS NULL AND r.retired IS NULL  
WHERE 
	f.id = :id