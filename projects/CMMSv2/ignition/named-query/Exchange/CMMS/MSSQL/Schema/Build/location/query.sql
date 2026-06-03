CREATE TABLE excmms_location (
	id INT NOT NULL IDENTITY
	, component_id INT NOT NULL
	, method_type VARCHAR(MAX) DEFAULT NULL
	, name VARCHAR(MAX)
	, min_quantity INT
	, max_quantity INT
	, active INT DEFAULT 1
	, PRIMARY KEY (id)
	, FOREIGN KEY (component_id) REFERENCES excmms_component(id)
)