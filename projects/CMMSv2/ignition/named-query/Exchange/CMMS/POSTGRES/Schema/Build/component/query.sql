CREATE TABLE IF NOT EXISTS excmms_component (
	id INT NOT NULL GENERATED ALWAYS AS IDENTITY
	, name TEXT
	, vendor_id INT NULL
	, active INT DEFAULT 1
	, PRIMARY KEY (id)
	, FOREIGN KEY (vendor_id) REFERENCES excmms_vendor(id)
)