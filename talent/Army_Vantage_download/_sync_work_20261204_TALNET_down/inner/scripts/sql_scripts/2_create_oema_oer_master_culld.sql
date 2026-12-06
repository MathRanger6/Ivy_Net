drop table if exists oema_oer_master_culld;
create table oema_oer_master_culld as 
	select * from oema_oer_master
	where rated_ofcr not IN (SELECT * from ref_cull_pids)
	ORDER BY eval_thru_dt