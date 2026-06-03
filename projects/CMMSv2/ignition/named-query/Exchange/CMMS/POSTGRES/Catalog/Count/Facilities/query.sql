SELECT 
	JSON_BUILD_OBJECT(
		'sites', tbl.sites
		, 'equipment', tbl.equipment
	) AS counts
FROM 
(
	SELECT
		(SELECT COUNT(id) FROM excmms_site WHERE active = 1) AS sites
		, (SELECT COUNT(id) FROM excmms_equipment WHERE active = 1) AS equipment
) AS tbl
	