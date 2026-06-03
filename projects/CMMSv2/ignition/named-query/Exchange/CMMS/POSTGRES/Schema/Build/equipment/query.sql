CREATE TABLE IF NOT EXISTS excmms_equipment (
	id INT NOT NULL GENERATED ALWAYS AS IDENTITY
	, name VARCHAR(100) 
	, vendor_id INT NULL
	, site_id INT NOT NULL
	, tag_path TEXT NULL
	, last_maintenance DOUBLE PRECISION DEFAULT 0
	, active INT DEFAULT 1
	, PRIMARY KEY (id)
	, FOREIGN KEY (vendor_id) REFERENCES excmms_vendor(id)
	, FOREIGN KEY (site_id) REFERENCES excmms_site(id)
	, UNIQUE (name, site_id, tag_path)
)