SELECT 
	s.setting,
	s.category,
	s.value_number,
	s.value_string,
	CASE WHEN s.value_blob IS NOT NULL THEN s.id ELSE NULL END value_blob_location
FROM 
	forms_form_settings s
WHERE 
	s.form_id = :formId
ORDER BY 
	s.setting ASC