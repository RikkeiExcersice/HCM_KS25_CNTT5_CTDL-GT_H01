from hang_doi import LinkedQueue


def test_roi_may_cuoi_hang():
    queue = LinkedQueue()
    queue.enqueue("BH-111")
    queue.enqueue("BH-222")
    queue.enqueue("BH-333")

    result = queue.roi_hang("BH-333")
    queue.enqueue("BH-444")

    assert result is True
    assert queue.to_list() == ["BH-111", "BH-222", "BH-444"]
    assert queue.size() == 3


def test_roi_may_dau_hang():
    queue = LinkedQueue()
    queue.enqueue("BH-111")
    queue.enqueue("BH-222")

    result = queue.roi_hang("BH-111")

    assert result is True
    assert queue.to_list() == ["BH-222"]
    assert queue.dequeue() == "BH-222"
    assert queue.size() == 0