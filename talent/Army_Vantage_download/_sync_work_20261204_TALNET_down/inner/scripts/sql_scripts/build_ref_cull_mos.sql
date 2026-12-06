-- This script builds and populates the 'ref_cull_mos' 
-- reference table with MOS codes that are undesireable
-- for downstream analysis to filter the master dataframes

drop table if exists ref_cull_mos;

create table ref_cull_mos (pri_svc_occ_cd varchar(10));

copy ref_cull_mos(pri_svc_occ_cd)
from '/winbucket_link/MOSCULL.csv'
with (FORMAT csv, HEADER true);

create index idx_pri_svc_occ_cd on ref_cull_mos(pri_svc_occ_cd);

