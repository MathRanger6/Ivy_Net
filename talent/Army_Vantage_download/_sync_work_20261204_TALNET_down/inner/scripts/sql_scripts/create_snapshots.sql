DROP TABLE IF EXISTS snapshots;

CREATE TABLE snapshots AS 
	SELECT DISTINCT snpsht_dt FROM study_talent_net.mv_master_ad_army_qtr_v3a
	ORDER BY snpsht_dt;
	
CREATE INDEX idx_snpsht_dt_on_snapshots on snapshots(snpsht_dt);
