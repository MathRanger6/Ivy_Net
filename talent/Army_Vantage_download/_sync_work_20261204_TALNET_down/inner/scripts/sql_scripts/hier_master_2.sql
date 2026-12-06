select distinct hierarchy_depth, utc_unit_type_enu
from lkup_hier_master
where compo = '1' 
--and hierarchy_depth = 11
and ulc_unit_level_enu = 'Troop'
-- and tpsn5_troop_program_seq_grp = 'CAVALRY BDE'
order by utc_unit_type_enu