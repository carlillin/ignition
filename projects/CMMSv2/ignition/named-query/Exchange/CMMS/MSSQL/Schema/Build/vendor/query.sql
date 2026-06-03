CREATE TABLE excmms_vendor (
	id INT NOT NULL IDENTITY
	, name VARCHAR(MAX)
	, active INT DEFAULT 1
	, PRIMARY KEY (id)
)