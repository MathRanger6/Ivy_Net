select DISTINCT   
ulc_unit_level_enu, utc_unit_type_enu,
RIGHT(UIC_PDE,4) PDE, cast(hierarchy_depth as integer),udc_unit_descriptor_enu
from lkup_hier_fy2019 lk
where lk.ulc_unit_level_enu = 'Company'
and lk.compo='1'
and udc_unit_descriptor_cd in ('A','D')
order by utc_unit_type_enu

