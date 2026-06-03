CREATE TABLE excmms_inventory (
	id INT NOT NULL IDENTITY
	, location_id INT NOT NULL
	, identifier VARCHAR(MAX) DEFAULT NULL
	, used INT DEFAULT 0
	, active INT DEFAULT 0
	, entered_time DATETIME2(0) DEFAULT CURRENT_TIMESTAMP
	, PRIMARY KEY (id)
	, FOREIGN KEY (location_id) REFERENCES excmms_location(id)
)