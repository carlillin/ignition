SELECT
	rs.id, 
	r.response_sequence, 
	r.answer_number, 
	r.answer_string, 
	CASE WHEN r.answer_blob IS NOT NULL THEN r.id ELSE NULL END answer_blob_location
FROM 
	forms_form_response_questions r 
		JOIN forms_form_responses rs ON rs.id = r.response_id 
WHERE 
	r.question_id = :questionId AND 
	rs.retired IS NULL AND ((:submitted = 1 AND rs.submitted IS NOT NULL) OR (NOT :submitted = 1)) AND 
	(:responseId IS NULL OR r.response_id = :responseId) 
ORDER BY 
	r.response_id ASC, r.response_sequence ASC, r.id ASC