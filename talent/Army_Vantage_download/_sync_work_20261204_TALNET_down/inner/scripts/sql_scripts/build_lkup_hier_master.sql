CREATE TABLE lkup_hier_master AS
SELECT * FROM pde_lookup.lkup_fms_uic_hierarchy_fy2018 UNION
SELECT * FROM pde_lookup.lkup_fms_uic_hierarchy_fy2019 UNION
SELECT * FROM pde_lookup.lkup_fms_uic_hierarchy_fy2020 UNION
SELECT * FROM pde_lookup.lkup_fms_uic_hierarchy_fy2021