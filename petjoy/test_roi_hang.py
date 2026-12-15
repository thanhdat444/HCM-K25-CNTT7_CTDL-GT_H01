"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục petjoy: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_thu_cung_cuoi_hang():
    # HOAN_THIEN
    hang = LinkedQueue()

    hang.enqueue("Cho")
    hang.enqueue("Meo")
    hang.enqueue("Vit")

    assert hang.roi_hang("Vit") == True

    hang.enqueue("Khi")

    assert hang.dequeue() == "Cho"
    assert hang.dequeue() == "Meo"
    assert hang.dequeue() == "Khi"


def test_roi_thu_cung_dau_hang():
    hang = LinkedQueue()

    hang.enqueue("Cho")
    hang.enqueue("Meo")

    assert hang.roi_hang("Cho") == True

    assert hang.dequeue() == "Meo"
