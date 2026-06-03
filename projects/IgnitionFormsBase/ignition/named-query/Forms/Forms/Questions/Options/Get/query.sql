SELECT 
	o.id,
	o.order_index,
	o.option_value,
	o.other,
	o.action,
	n.order_index next_section,
	o.next_section_id 
FROM 
	forms_form_question_options o 
		LEFT JOIN forms_form_sections n ON n.id = o.next_section_id 
WHERE 
	o.question_id = :questionId
ORDER BY 
	o.order_index ASC