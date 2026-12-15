"""Phần 1 (AI-0): Bộ kiểm thử tự viết cho LinkedQueue, LinkedStack và LichSac."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_ngoai_le():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.to_list() == []
    assert q.roi_hang("51K-123.45") is False

    for fn in (q.dequeue, q.peek):
        da_bao_loi = False
        try:
            fn()
        except IndexError as e:
            assert str(e) == "hàng đợi rỗng"
            da_bao_loi = True
        assert da_bao_loi is True


def test_queue_mot_phan_tu_va_them_lai():
    q = LinkedQueue()
    q.enqueue("X1")
    assert q.size() == 1
    assert q.peek() == "X1"
    assert q.dequeue() == "X1"
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None and q.tail is None

    q.enqueue("X2")
    q.enqueue("X3")
    assert q.size() == 2
    assert q.to_list() == ["X2", "X3"]
    assert q.dequeue() == "X2"
    assert q.dequeue() == "X3"
    assert q.head is None and q.tail is None


def test_queue_roi_hang_cac_vi_tri():
    q1 = LinkedQueue()
    q1.enqueue("A")
    assert q1.roi_hang("A") is True
    assert q1.is_empty() is True
    assert q1.size() == 0
    assert q1.head is None and q1.tail is None
    q1.enqueue("B")
    assert q1.to_list() == ["B"]

    q2 = LinkedQueue()
    for x in ["A", "B", "C", "D"]:
        q2.enqueue(x)
    assert q2.roi_hang("Z") is False
    assert q2.size() == 4

    assert q2.roi_hang("A") is True
    assert q2.to_list() == ["B", "C", "D"]
    assert q2.size() == 3

    assert q2.roi_hang("D") is True
    assert q2.to_list() == ["B", "C"]
    q2.enqueue("E")
    assert q2.to_list() == ["B", "C", "E"]
    assert q2.size() == 3


def test_stack_bien_va_clear():
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0

    for fn in (s.pop, s.peek):
        da_bao_loi = False
        try:
            fn()
        except IndexError as e:
            assert str(e) == "ngăn xếp rỗng"
            da_bao_loi = True
        assert da_bao_loi is True

    s.push(10)
    s.push(20)
    assert s.size() == 2
    assert s.peek() == 20
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0

    s.push(30)
    assert s.pop() == 30
    assert s.is_empty() is True


def test_lich_sac_ngoai_le_va_hoan_tac_rong():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-999.99") is False

    lich.dat_lich("51K-111.11")
    da_bao_loi = False
    try:
        lich.dat_lich("51K-111.11")
    except ValueError as e:
        assert str(e) == "Xe đã có lịch sạc"
        da_bao_loi = True
    assert da_bao_loi is True
    assert lich.ds_lich == ["51K-111.11"]


def test_lich_sac_xoa_lam_lai_khi_co_thao_tac_moi():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.dat_lich("51K-333.33")

    assert lich.huy_lich("51K-222.22") is True
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33"]

    lich.dat_lich("51K-444.44")
    assert lich.lam_lai() is None

    assert lich.hoan_tac() == "51K-444.44"
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.hoan_tac() == "51K-222.22"
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.hoan_tac() is None
    assert lich.ds_lich == []

    assert lich.lam_lai() == "51K-111.11"
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]
