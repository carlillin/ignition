SELECT 
	r.id,
	r.started,
	r.startedby,
	r.submitted,
	r.submittedby,
	r.ipaddress
FROM 
	forms_form_responses r 
WHERE 
	r.form_id = :formId AND 
	r.submitted IS NOT NULL AND r.retired IS NULL AND 
	(:responseId IS NULL OR r.id = :responseId)
ORDER BY 
	r.id ASC