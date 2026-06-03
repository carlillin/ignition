INSERT INTO 
	forms_form_settings
	(form_id, setting, category, value_number, value_string, value_blob)
VALUES
	(:formId, :setting, :category, :valueNumber, :valueString, CONVERT(VARBINARY(MAX), :valueBlob))