SELECT 
	s.setting,
	s.value_number,
	s.value_string,
	CASE WHEN s.value_blob IS NOT NULL THEN s.id ELSE NULL END value_blob_location
FROM 
	forms_form_question_settings s
WHERE 
	s.question_id = :questionId
ORDER BY 
	s.setting ASC