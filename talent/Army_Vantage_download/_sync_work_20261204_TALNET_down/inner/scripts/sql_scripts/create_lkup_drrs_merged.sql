drop table if exists lkup_drrs_merged;
create table lkup_drrs_merged as 
SELECT * FROM pde_lookup.lkup_fms_drrs_merged