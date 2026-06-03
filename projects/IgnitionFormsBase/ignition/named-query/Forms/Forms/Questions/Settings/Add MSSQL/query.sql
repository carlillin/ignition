INSERT INTO 
	forms_form_question_settings
	(question_id, setting, value_number, value_string, value_blob)
VALUES
	(:questionId, :setting, :valueNumber, :valueString, CONVERT(VARBINARY(MAX), :valueBlob))