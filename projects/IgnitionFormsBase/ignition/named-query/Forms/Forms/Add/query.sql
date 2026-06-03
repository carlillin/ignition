INSERT INTO 
	forms_forms
	(uuid, name, description, revision, created, createdby, folderid)
VALUES
	(:uuid, :name, :description, :revision, CURRENT_TIMESTAMP, :createdBy, :folderId)
	