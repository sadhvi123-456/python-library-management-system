from library_system.member import Member

def test_member_limit():
    member = Member("Test", "M1")
    assert member.can_borrow()
