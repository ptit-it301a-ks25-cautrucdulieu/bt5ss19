from len_xe import boarding_order


def test_kich_ban_mau_va_khong_sua_dau_vao():
    app = [("07:05", "V512"), ("07:20", "V430"), ("08:00", "V601")]
    counter = [("07:05", "V108"), ("07:40", "V220"), ("09:10", "V305")]
    app_copy = app.copy()
    counter_copy = counter.copy()
    assert boarding_order(app, counter) == ["V512", "V108", "V430", "V220", "V601", "V305"]
    assert app == app_copy
    assert counter == counter_copy


def test_mot_nguon_rong():
    assert boarding_order([], [("07:00", "C1")]) == ["C1"]
    assert boarding_order([("07:00", "A1")], []) == ["A1"]


def test_hai_nguon_rong():
    assert boarding_order([], []) == []


def test_cung_gio_uu_tien_app():
    assert boarding_order([("08:00", "APP")], [("08:00", "COUNTER")]) == ["APP", "COUNTER"]


def test_quay_con_nhieu_khi_app_het():
    app = [("07:00", "A1")]
    counter = [("07:01", "C1"), ("07:02", "C2"), ("07:03", "C3")]
    assert boarding_order(app, counter) == ["A1", "C1", "C2", "C3"]


def test_app_con_nhieu_khi_quay_het():
    app = [("07:00", "A1"), ("07:01", "A2"), ("07:02", "A3")]
    counter = [("07:01", "C1")]
    app = [("07:00", "A1"), ("07:02", "A2"), ("07:03", "A3")]
    assert boarding_order(app, counter) == ["A1", "C1", "A2", "A3"]
