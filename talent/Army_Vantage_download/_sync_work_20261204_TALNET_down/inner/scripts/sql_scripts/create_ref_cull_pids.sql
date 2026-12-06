-- This script takes approximately xx minutes to run 
-- without the index command
drop index if exists idx_pid_pde_on_ref_cull_pids_trash;
drop table if exists ref_cull_pids_trash cascade;
-- This uses the ref_cull_mos list of bad MOS's (ref_cull_mos) to create a list of
-- bad pid_pde's, ie those pid_pde's that have every been listed with
-- One of the forbidden MOS's

create table working as select pid_pde 
from study_talent_net.mv_fouo_uz_master_ad_army_v3a mastery
join pids_o_trash trash on mastery.pid_pde = trash.pid_pde
where (SUBSTR(pri_svc_occ_cd,1,3) IN (select * from an_levinec.ref_cull_mos));
create index idx_pid_pde_on_working on working(pid_pde);
create table ref_cull_pids_trash as select distinct pid_pde from working;

drop index if exists idx_pid_pde_on_working;
drop table if exists working cascade;