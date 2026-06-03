SELECT 
	q.id,
	q.order_index,
	q.question_type,
	q.question,
	q.required,
	q.icon 
FROM 
	forms_form_questions q 
WHERE 
	q.section_id = :sectionId
ORDER BY 
	q.order_index ASC