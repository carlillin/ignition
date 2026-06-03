SELECT 
	s.id,
	s.order_index,
	s.name,
	s.description,
	s.action,
	n.order_index next_section,
	s.next_section_id  
FROM 
	forms_form_sections s 
		LEFT JOIN forms_form_sections n ON n.id = s.next_section_id 
WHERE 
	s.form_id = :formId
ORDER BY 
	s.order_index ASC