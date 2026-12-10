"""Test do AI viết kèm ai_bang_tin.py. Chạy: python -m pytest -q test_ai_bang_tin.py"""
from ai_bang_tin import count_with_prefix, oldest, remove_all
from bang_tin import Node, NoticeBoard


def chain(ids):
    """Tạo bảng tin bằng cách nối node có sẵn (không cần post), gán head, tail, size."""
    board = NoticeBoard()
    for nid in reversed(ids):
        board.head = Node(nid, board.head)
        if board.tail is None:
            board.tail = board.head
    board.size = len(ids)
    return board


def test_remove_all_two_places():
    board = chain(["TB1", "KT2", "TB1", "TB3"])
    assert remove_all(board, "TB1") == 2
    assert board.to_text() == "KT2 -> TB3 -> None"
    assert board.size == 2


def test_remove_all_missing():
    board = chain(["TB1", "TB2"])
    assert remove_all(board, "TB9") == 0
    assert board.to_text() == "TB1 -> TB2 -> None"


def test_count_with_prefix():
    assert count_with_prefix(chain(["KT1", "TB2", "KT3"]), "KT") == 2
    assert count_with_prefix(chain([]), "KT") == 0


def test_oldest():
    assert oldest(chain(["TB3", "TB2", "TB1"])) == "TB1"


# --- Các test biên bổ sung (test_em_*) ---

def test_em_remove_all_consecutive_and_tail():
    board = chain(["TB1", "TB2", "TB2", "TB3", "TB2"])
    assert remove_all(board, "TB2") == 3
    assert board.to_text() == "TB1 -> TB3 -> None"
    assert board.size == 2
    assert board.tail.value == "TB3"


def test_em_remove_all_everything_and_empty():
    board = chain(["TB1", "TB1"])
    assert remove_all(board, "TB1") == 2
    assert board.to_text() == "None"
    assert board.size == 0
    assert board.head is None
    assert board.tail is None

    empty_board = chain([])
    assert remove_all(empty_board, "TB1") == 0
    assert empty_board.size == 0
    assert empty_board.tail is None


def test_em_count_with_prefix_all_and_consecutive():
    board = chain(["KT01", "KT02", "KT03"])
    assert count_with_prefix(board, "KT") == 3
    assert count_with_prefix(board, "") == 3


def test_em_oldest_empty_and_single():
    assert oldest(chain([])) is None
    assert oldest(chain(["TB1"])) == "TB1"
