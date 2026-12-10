"""UserGroup grant helper used by lesson search lock filtering."""

from src.services.courses.locks import usergroup_granted_resource_uuids_select


def test_usergroup_granted_resource_uuids_select_filters_by_org():
    stmt = usergroup_granted_resource_uuids_select(acting_user_id=42, org_id=7)
    compiled = str(stmt.compile(compile_kwargs={"literal_binds": True}))
    assert "usergroup.org_id" in compiled or "usergroup_id" in compiled
    assert "42" in compiled
    assert "7" in compiled
    assert "DISTINCT" in compiled.upper()