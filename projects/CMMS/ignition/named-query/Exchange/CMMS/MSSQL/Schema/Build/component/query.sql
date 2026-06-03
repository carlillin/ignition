CREATE TABLE excmms_component (
	id INT NOT NULL IDENTITY
	, name VARCHAR(MAX)
	, vendor_id INT NULL
	, active INT DEFAULT 1
	, PRIMARY KEY (id)
	, FOREIGN KEY (vendor_id) REFERENCES excmms_vendor(id)
)