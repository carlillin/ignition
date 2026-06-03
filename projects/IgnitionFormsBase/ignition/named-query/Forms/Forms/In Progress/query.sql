SELECT 
	r.id,
	f.uuid,
	f.name,
	f.description,
	f.revision,
	r.started,
	r.startedby,
	'dynamic_form' AS type
FROM 
	forms_form_responses r
		JOIN forms_forms f ON f.id = r.form_id
WHERE 
	r.submitted IS NULL AND r.retired IS NULL AND 
	(
		r.startedby = :username OR 
		r.deviceid = :deviceid OR
		r.ipaddress = :ipaddress
	)  
ORDER BY 
	r.started DESC